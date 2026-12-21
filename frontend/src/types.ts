export interface Course {
  id: number
  code: string
  name: string
  credits: number
  term: number
  category: string
  difficulty: number
  tags: string[]
  prereqs: number[]
}

export interface Profile {
  grade: string
  major: string
  target: string
  weekly_hours: number
  max_credits: number
  completed: number[]
}

export interface PlanItem {
  course: Course
  score: number
  reason: string
}

export interface PlanResponse {
  items: PlanItem[]
  total_credits: number
  warnings: string[]
}

export interface GraphNode {
  id: number
  name: string
  code: string
  term: number
  category: string
  credits: number
}

export interface GraphData {
  nodes: GraphNode[]
  edges: { source: number; target: number }[]
}

export interface ChatResult {
  configured: boolean
  reply: string
}
