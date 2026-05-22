"use client"

import { useEffect, useState } from "react"
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card"
import { Button } from "@/components/ui/button"
import { Upload, ArrowRight, BookOpen, Clock } from "lucide-react"
import Link from "next/link"
import { useAuth } from "@/lib/auth-context"

export default function Dashboard() {
  const { token } = useAuth()
  const [uploads, setUploads] = useState<any[]>([]) // eslint-disable-line @typescript-eslint/no-explicit-any

  useEffect(() => {
    if (token) {
      fetch("http://localhost:8000/uploads/", {
        headers: { "Authorization": `Bearer ${token}` }
      })
      .then(res => res.json())
      .then(data => {
        if (Array.isArray(data)) setUploads(data)
      })
    }
  }, [token])

  return (
    <div className="space-y-8">
      <div className="flex justify-between items-center">
        <h1 className="text-3xl font-bold">Welcome back, Student</h1>
        <Link href="/upload">
          <Button className="gap-2">
            <Upload size={18} />
            Upload New Paper
          </Button>
        </Link>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <Card className="md:col-span-2">
          <CardHeader>
            <CardTitle>Recent Activity</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="space-y-4">
              {uploads.length > 0 ? (
                uploads.slice(0, 5).map((item, i) => (
                  <div key={i} className="flex items-center justify-between p-4 border rounded-lg hover:bg-muted/50 transition-colors cursor-pointer">
                    <div className="flex items-center gap-4">
                      <div className="p-2 bg-primary/10 rounded-lg text-primary">
                        <BookOpen size={20} />
                      </div>
                      <div>
                        <p className="font-medium">{item.filename}</p>
                        <p className="text-xs text-muted-foreground flex items-center gap-1">
                          <Clock size={12} /> {new Date(item.created_at).toLocaleDateString()}
                        </p>
                      </div>
                    </div>
                    <div className="flex items-center gap-4">
                      <span className={`text-xs px-2 py-1 rounded-full ${
                        item.status === "completed" ? "bg-green-500/10 text-green-500" :
                        item.status === "processing" ? "bg-yellow-500/10 text-yellow-500" : "bg-red-500/10 text-red-500"
                      }`}>
                        {item.status}
                      </span>
                      <ArrowRight size={16} className="text-muted-foreground" />
                    </div>
                  </div>
                ))
              ) : (
                <p className="text-center text-muted-foreground py-8">No recent activity. Upload a paper to get started!</p>
              )}
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardHeader>
            <CardTitle>Quick Insights</CardTitle>
          </CardHeader>
          <CardContent className="space-y-6">
            <div className="space-y-2">
              <p className="text-sm font-medium">Your Statistics</p>
              <div className="p-4 bg-primary/5 border border-primary/20 rounded-lg">
                <p className="text-lg font-bold">{uploads.length} Papers</p>
                <p className="text-xs text-muted-foreground">Analysed so far</p>
              </div>
            </div>
          </CardContent>
        </Card>
      </div>
    </div>
  )
}
