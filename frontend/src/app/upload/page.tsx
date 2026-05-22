"use client"

import { useState } from "react"
import { motion } from "framer-motion"
import { Upload, File, CheckCircle2, AlertCircle, Loader2 } from "lucide-react"
import { Button } from "@/components/ui/button"
import { Card, CardContent, CardHeader, CardTitle, CardDescription } from "@/components/ui/card"
import { Input } from "@/components/ui/input"
import { useAuth } from "@/lib/auth-context"

export default function UploadPage() {
  const { token } = useAuth()
  const [file, setFile] = useState<File | null>(null)
  const [subject, setSubject] = useState("")
  const [year, setYear] = useState("")
  const [status, setStatus] = useState<"idle" | "uploading" | "processing" | "success" | "error">("idle")
  const [progress, setProgress] = useState(0)

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files[0]) {
      setFile(e.target.files[0])
    }
  }

  const handleUpload = async () => {
    if (!file || !token) return

    setStatus("uploading")
    setProgress(10)

    const formData = new FormData()
    formData.append("file", file)
    if (year) formData.append("year", year)
    if (subject) formData.append("subject", subject)

    try {
      const res = await fetch("http://localhost:8000/uploads/", {
        method: "POST",
        headers: {
          "Authorization": `Bearer ${token}`
        },
        body: formData,
      })

      if (!res.ok) throw new Error("Upload failed")

      const data = await res.json()
      setProgress(50)
      setStatus("processing")

      // Poll for status
      const pollInterval = setInterval(async () => {
        const statusRes = await fetch(`http://localhost:8000/uploads/${data.id}`, {
          headers: { "Authorization": `Bearer ${token}` }
        })
        const statusData = await statusRes.json()
        if (statusData.status === "completed") {
          clearInterval(pollInterval)
          setProgress(100)
          setStatus("success")
        } else if (statusData.status === "failed") {
          clearInterval(pollInterval)
          setStatus("error")
        }
      }, 3000)

    } catch (error) {
      console.error(error)
      setStatus("error")
    }
  }

  return (
    <div className="max-w-4xl mx-auto space-y-8">
      <div>
        <h1 className="text-3xl font-bold">Upload Previous Year Papers</h1>
        <p className="text-muted-foreground">Upload your university exam PDFs and let AI analyze them.</p>
      </div>

      <Card>
        <CardHeader>
          <CardTitle>File Details</CardTitle>
          <CardDescription>Enter subject and year for better analysis accuracy.</CardDescription>
        </CardHeader>
        <CardContent className="space-y-4">
          <div className="grid grid-cols-2 gap-4">
            <div className="space-y-2">
              <label className="text-sm font-medium">Subject Name</label>
              <Input
                placeholder="e.g. Data Structures"
                value={subject}
                onChange={(e) => setSubject(e.target.value)}
              />
            </div>
            <div className="space-y-2">
              <label className="text-sm font-medium">Exam Year</label>
              <Input
                type="number"
                placeholder="e.g. 2023"
                value={year}
                onChange={(e) => setYear(e.target.value)}
              />
            </div>
          </div>

          <div
            className="border-2 border-dashed border-muted-foreground/25 rounded-xl p-12 text-center space-y-4 hover:border-primary/50 transition-colors cursor-pointer"
            onClick={() => document.getElementById('file-upload')?.click()}
          >
            <input
              id="file-upload"
              type="file"
              className="hidden"
              accept=".pdf"
              onChange={handleFileChange}
            />

            {file ? (
              <div className="flex flex-col items-center gap-2">
                <File className="w-12 h-12 text-primary" />
                <span className="font-medium">{file.name}</span>
                <span className="text-xs text-muted-foreground">{(file.size / 1024 / 1024).toFixed(2)} MB</span>
              </div>
            ) : (
              <div className="flex flex-col items-center gap-2">
                <div className="p-4 bg-primary/10 rounded-full">
                  <Upload className="w-8 h-8 text-primary" />
                </div>
                <p className="font-medium text-lg">Click to upload or drag and drop</p>
                <p className="text-sm text-muted-foreground">Only PDF files up to 20MB are supported</p>
              </div>
            )}
          </div>

          {status !== "idle" && (
            <motion.div
              initial={{ opacity: 0, y: 10 }}
              animate={{ opacity: 1, y: 0 }}
              className="p-4 rounded-lg bg-muted flex items-center justify-between"
            >
              <div className="flex items-center gap-3">
                {status === "uploading" || status === "processing" ? (
                  <Loader2 className="w-5 h-5 animate-spin text-primary" />
                ) : status === "success" ? (
                  <CheckCircle2 className="w-5 h-5 text-green-500" />
                ) : (
                  <AlertCircle className="w-5 h-5 text-destructive" />
                )}
                <span className="font-medium">
                  {status === "uploading" ? "Uploading..." :
                   status === "processing" ? "AI Analysis in progress..." :
                   status === "success" ? "Analysis Complete!" : "An error occurred"}
                </span>
              </div>
              <span className="text-sm text-muted-foreground">{progress}%</span>
            </motion.div>
          )}

          <Button
            className="w-full h-12 text-lg"
            disabled={!file || status === "uploading" || status === "processing"}
            onClick={handleUpload}
          >
            {status === "success" ? "Process Another" : "Start AI Analysis"}
          </Button>
        </CardContent>
      </Card>
    </div>
  )
}
