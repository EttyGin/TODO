export type Tag = {
  id: number
  name: string
  description?: string
}

export type Todo = {
  id: number
  title: string
  description?: string
  completed: boolean
  tags?: Tag[]
}