"use client"

import { useState } from "react"
import { Card, CardContent, CardHeader, CardTitle, CardDescription } from "@/components/ui/card"
import { Badge } from "@/components/ui/badge"
import { Input } from "@/components/ui/input"
import { Search, ChevronRight } from "lucide-react"

const topics = [
  {
    id: 1,
    name: "Normalization",
    summary: "Relational database design rules to reduce redundancy.",
    keywords: ["1NF", "2NF", "3NF", "BCNF", "Functional Dependency"],
    frequency: 12
  },
  {
    id: 2,
    name: "SQL Queries",
    summary: "Structured Query Language for data manipulation and definition.",
    keywords: ["SELECT", "JOIN", "GROUP BY", "Aggregate Functions"],
    frequency: 10
  },
  {
    id: 3,
    name: "Indexing",
    summary: "Techniques to speed up data retrieval operations.",
    keywords: ["B-Tree", "Hash Index", "Sparse Index", "Dense Index"],
    frequency: 8
  },
]

export default function TopicExplorer() {
  const [search, setSearch] = useState("")

  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-3xl font-bold">Topic Explorer</h1>
        <p className="text-muted-foreground">Browse through AI-clustered topics across all your papers.</p>
      </div>

      <div className="relative">
        <Search className="absolute left-3 top-1/2 -translate-y-1/2 text-muted-foreground" size={18} />
        <Input
          className="pl-10 h-12"
          placeholder="Search topics or keywords..."
          value={search}
          onChange={(e) => setSearch(e.target.value)}
        />
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {topics.map((topic) => (
          <Card key={topic.id} className="hover:border-primary/50 transition-all cursor-pointer group">
            <CardHeader>
              <div className="flex justify-between items-start">
                <CardTitle className="group-hover:text-primary transition-colors">{topic.name}</CardTitle>
                <Badge variant="secondary">{topic.frequency} Appearances</Badge>
              </div>
              <CardDescription>{topic.summary}</CardDescription>
            </CardHeader>
            <CardContent>
              <div className="flex flex-wrap gap-2">
                {topic.keywords.map((kw) => (
                  <Badge key={kw} variant="outline" className="text-[10px]">{kw}</Badge>
                ))}
              </div>
              <div className="mt-4 flex items-center text-xs text-primary font-medium opacity-0 group-hover:opacity-100 transition-opacity">
                View related questions <ChevronRight size={14} />
              </div>
            </CardContent>
          </Card>
        ))}
      </div>
    </div>
  )
}
