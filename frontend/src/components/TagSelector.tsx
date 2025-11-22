import React, { useState } from 'react'
import { useTags } from '../hooks'
import type { Tag } from '../types'

interface TagSelectorProps {
  selectedTags?: Tag[]
  onTagsChange?: (tags: Tag[]) => void
  onCreateNewTag?: (tag: Omit<Tag, 'id'>) => Promise<Tag>
}

export const TagSelector: React.FC<TagSelectorProps> = ({
  selectedTags = [],
  onTagsChange,
  onCreateNewTag,
}) => {
  const { tags, createTag } = useTags()
  const [isCreatingNew, setIsCreatingNew] = useState(false)
  const [newTagName, setNewTagName] = useState('')
  const [newTagDescription, setNewTagDescription] = useState('')

  const handleAddTag = (tag: Tag) => {
    if (!selectedTags.find(t => t.id === tag.id)) {
      onTagsChange?.([...selectedTags, tag])
    }
  }

  const handleRemoveTag = (tagId: number) => {
    onTagsChange?.(selectedTags.filter(t => t.id !== tagId))
  }

  const handleCreateNewTag = async () => {
    if (!newTagName.trim()) return

    try {
      const newTag = await createTag({
        name: newTagName,
        description: newTagDescription,
      })

      if (onCreateNewTag) {
        await onCreateNewTag(newTag as Omit<Tag, 'id'>)
      }

      setNewTagName('')
      setNewTagDescription('')
      setIsCreatingNew(false)

      // Auto-select the new tag
      handleAddTag(newTag)
    } catch (error) {
      console.error('Failed to create tag:', error)
    }
  }

  return (
    <div className="tag-selector">
      <div className="selected-tags">
        <h4>Selected Tags:</h4>
        <div className="tags-list">
          {selectedTags.length === 0 ? (
            <p className="no-tags">No tags selected</p>
          ) : (
            selectedTags.map(tag => (
              <span key={tag.id} className="tag-badge">
                {tag.name}
                <button
                  className="tag-remove"
                  onClick={() => handleRemoveTag(tag.id)}
                  title="Remove tag"
                >
                  ×
                </button>
              </span>
            ))
          )}
        </div>
      </div>

      <div className="available-tags">
        <h4>Available Tags:</h4>
        <div className="tags-grid">
          {tags.map(tag => (
            <button
              key={tag.id}
              className={`tag-option ${
                selectedTags.find(t => t.id === tag.id) ? 'selected' : ''
              }`}
              onClick={() => handleAddTag(tag)}
              title={tag.description}
            >
              {tag.name}
            </button>
          ))}
        </div>
      </div>

      <div className="create-tag">
        {!isCreatingNew ? (
          <button
            className="btn-create-tag"
            onClick={() => setIsCreatingNew(true)}
          >
            + Create New Tag
          </button>
        ) : (
          <div className="create-tag-form">
            <input
              type="text"
              placeholder="Tag name..."
              value={newTagName}
              onChange={e => setNewTagName(e.target.value)}
              className="tag-input"
            />
            <input
              type="text"
              placeholder="Description (optional)..."
              value={newTagDescription}
              onChange={e => setNewTagDescription(e.target.value)}
              className="tag-input"
            />
            <div className="create-tag-actions">
              <button
                className="btn-save"
                onClick={handleCreateNewTag}
                disabled={!newTagName.trim()}
              >
                Create
              </button>
              <button
                className="btn-cancel"
                onClick={() => {
                  setIsCreatingNew(false)
                  setNewTagName('')
                  setNewTagDescription('')
                }}
              >
                Cancel
              </button>
            </div>
          </div>
        )}
      </div>
    </div>
  )
}
