"use client"

import { createContext, useContext, useState, useEffect } from "react"

const AuthContext = createContext<any>(null) // eslint-disable-line @typescript-eslint/no-explicit-any

export function AuthProvider({ children }: { children: React.ReactNode }) {
  const [user] = useState<any>(null) // eslint-disable-line @typescript-eslint/no-explicit-any
  const [token, setToken] = useState<string | null>(null)

  useEffect(() => {
    const savedToken = localStorage.getItem("token")
    if (savedToken) setToken(savedToken)
  }, [])

  const login = async (formData: FormData) => {
    const res = await fetch("http://localhost:8000/auth/login", {
      method: "POST",
      body: formData,
    })
    const data = await res.json()
    if (data.access_token) {
      setToken(data.access_token)
      localStorage.setItem("token", data.access_token)
      return true
    }
    return false
  }

  return (
    <AuthContext.Provider value={{ user, token, login }}>
      {children}
    </AuthContext.Provider>
  )
}

export const useAuth = () => useContext(AuthContext)
