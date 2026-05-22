"use client"

import { useState } from "react"
import { Send, User, Bot, Loader2 } from "lucide-react"
import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"
import { Card, CardContent } from "@/components/ui/card"

export default function ChatPage() {
  const [messages, setMessages] = useState([
    { role: "assistant", content: "Hi! I'm your ExamIQ Study Assistant. You can ask me anything about the Previous Year Papers you've uploaded." }
  ])
  const [input, setInput] = useState("")
  const [loading, setLoading] = useState(false)

  const handleSend = async () => {
    if (!input.trim()) return

    const userMsg = { role: "user", content: input }
    setMessages(prev => [...prev, userMsg])
    setInput("")
    setLoading(true)

    // Simulate AI response
    setTimeout(() => {
      const botMsg = {
        role: "assistant",
        content: `Based on your PYQs, the topic of "${input}" has appeared 5 times in the last 3 years, mostly as 10-mark questions. I recommend focusing on the fundamental principles first.`
      }
      setMessages(prev => [...prev, botMsg])
      setLoading(false)
    }, 1500)
  }

  return (
    <div className="flex flex-col h-[calc(100vh-8rem)]">
      <div className="mb-6">
        <h1 className="text-3xl font-bold">AI Study Assistant</h1>
        <p className="text-muted-foreground">Ask doubts from your uploaded papers.</p>
      </div>

      <Card className="flex-1 overflow-hidden flex flex-col">
        <CardContent className="flex-1 overflow-y-auto p-6 space-y-6">
          {messages.map((msg, i) => (
            <div key={i} className={`flex gap-4 ${msg.role === "user" ? "flex-row-reverse" : ""}`}>
              <div className={`p-2 rounded-full h-10 w-10 flex items-center justify-center shrink-0 ${
                msg.role === "assistant" ? "bg-primary/10 text-primary" : "bg-muted"
              }`}>
                {msg.role === "assistant" ? <Bot size={20} /> : <User size={20} />}
              </div>
              <div className={`p-4 rounded-2xl max-w-[80%] ${
                msg.role === "assistant" ? "bg-muted text-foreground" : "bg-primary text-primary-foreground"
              }`}>
                <p className="text-sm leading-relaxed">{msg.content}</p>
              </div>
            </div>
          ))}
          {loading && (
            <div className="flex gap-4">
              <div className="p-2 rounded-full bg-primary/10 text-primary h-10 w-10 flex items-center justify-center">
                <Bot size={20} />
              </div>
              <div className="p-4 rounded-2xl bg-muted flex items-center gap-2">
                <Loader2 size={16} className="animate-spin" />
                <span className="text-sm">Thinking...</span>
              </div>
            </div>
          )}
        </CardContent>

        <div className="p-4 border-t bg-card">
          <form
            className="flex gap-2"
            onSubmit={(e) => { e.preventDefault(); handleSend(); }}
          >
            <Input
              placeholder="Ask a doubt (e.g. explain normalization)..."
              className="flex-1 h-12"
              value={input}
              onChange={(e) => setInput(e.target.value)}
            />
            <Button size="icon" className="h-12 w-12" type="submit" disabled={loading}>
              <Send size={20} />
            </Button>
          </form>
        </div>
      </Card>
    </div>
  )
}
