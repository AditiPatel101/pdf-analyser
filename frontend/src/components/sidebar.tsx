"use client"

import Link from "next/link"
import { usePathname } from "next/navigation"
import { cn } from "@/lib/utils"
import {
  LayoutDashboard,
  Upload,
  BarChart2,
  BookOpen,
  MessageSquare,
  Settings,
  LogOut
} from "lucide-react"

const menuItems = [
  { icon: LayoutDashboard, label: "Dashboard", href: "/" },
  { icon: Upload, label: "Upload PYQ", href: "/upload" },
  { icon: BarChart2, label: "Analysis", href: "/analysis" },
  { icon: BookOpen, label: "Topic Explorer", href: "/topics" },
  { icon: MessageSquare, label: "AI Assistant", href: "/chat" },
]

export default function Sidebar() {
  const pathname = usePathname()

  return (
    <div className="w-64 border-r bg-card flex flex-col">
      <div className="p-6">
        <h1 className="text-2xl font-bold text-primary">ExamIQ</h1>
      </div>
      <nav className="flex-1 px-4 space-y-2">
        {menuItems.map((item) => (
          <Link
            key={item.href}
            href={item.href}
            className={cn(
              "flex items-center gap-3 px-4 py-2 rounded-lg transition-colors",
              pathname === item.href
                ? "bg-primary text-primary-foreground"
                : "hover:bg-muted text-muted-foreground"
            )}
          >
            <item.icon size={20} />
            <span>{item.label}</span>
          </Link>
        ))}
      </nav>
      <div className="p-4 border-t space-y-2">
        <button className="flex items-center gap-3 px-4 py-2 w-full text-muted-foreground hover:bg-muted rounded-lg transition-colors">
          <Settings size={20} />
          <span>Settings</span>
        </button>
        <button className="flex items-center gap-3 px-4 py-2 w-full text-destructive hover:bg-destructive/10 rounded-lg transition-colors">
          <LogOut size={20} />
          <span>Logout</span>
        </button>
      </div>
    </div>
  )
}
