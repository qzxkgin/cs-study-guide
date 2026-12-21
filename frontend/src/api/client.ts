import type { ChatResult, Course, GraphData, PlanResponse, Profile } from '../types'

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(`/api${path}`, {
    headers: { 'Content-Type': 'application/json' },
    ...init,
  })
  if (!response.ok) {
    const text = await response.text()
    throw new Error(`${response.status} ${text}`)
  }
  return response.json() as Promise<T>
}

export function fetchCourses(): Promise<Course[]> {
  return request<Course[]>('/courses')
}

export function fetchGraph(): Promise<GraphData> {
  return request<GraphData>('/graph')
}

export function buildPlan(profile: Profile, targetTerm: number): Promise<PlanResponse> {
  return request<PlanResponse>('/plan', {
    method: 'POST',
    body: JSON.stringify({ profile, target_term: targetTerm }),
  })
}

export function chat(messages: { role: string; content: string }[]): Promise<ChatResult> {
  return request<ChatResult>('/chat', {
    method: 'POST',
    body: JSON.stringify({ messages }),
  })
}
