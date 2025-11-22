import { useState, useEffect } from 'react'
import { tagApi } from '../services/todoApi'
import type { Tag } from '../types'

export const useTags = () => {
  const [tags, setTags] = useState<Tag[]>([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)

  const fetchTags = async () => {
    try {
      setLoading(true)
      const data = await tagApi.getAll()
      setTags(data)
      setError(null)
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to fetch tags')
    } finally {
      setLoading(false)
    }
  }

  const createTag = async (tag: Omit<Tag, 'id'>) => {
    try {
      const newTag = await tagApi.create(tag)
      setTags([...tags, newTag])
      return newTag
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to create tag')
      throw err
    }
  }

  const updateTag = async (id: number, tag: Omit<Tag, 'id'>) => {
    try {
      const updated = await tagApi.update(id, tag)
      setTags(tags.map(t => t.id === id ? updated : t))
      return updated
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to update tag')
      throw err
    }
  }

  const deleteTag = async (id: number) => {
    try {
      await tagApi.delete(id)
      setTags(tags.filter(t => t.id !== id))
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to delete tag')
      throw err
    }
  }

  useEffect(() => {
    fetchTags()
  }, [])

  return {
    tags,
    loading,
    error,
    fetchTags,
    createTag,
    updateTag,
    deleteTag,
  }
}
