import { Paper, Group, Checkbox, TextInput, ActionIcon, Text, Stack } from '@mantine/core'
import { IconEdit, IconTrash, IconCheck, IconX } from '@tabler/icons-react'
import { useState } from 'react'
import type { Todo } from '../types/todo'

// פלטת גווני פסטל עדינים
const PASTEL_COLORS = [
  '#FFD4D9', // ורוד עדין
  '#FFE5D9', // אפרסק עדין
  '#FFFAD9', // צהוב עדין
  '#E5F5E1', // ירוק עדין
  '#D9E7FF', // כחול עדין
  '#F0E5F5', // סגול עדין
  '#E8D9FF', // לבנדר עדין
  '#D9F0F5', // טורקיז עדין
  '#FFD9E8', // ורוד בהיר
  '#E8FFD9', // ירוק בהיר עדין
]

// פונקציה להשגת צבע אקראי עדין
const getRandomPastelColor = (id: number) => {
  // השתמש ב-ID כדי להבטיח עקביות (אותו תג תמיד יקבל אותו צבע)
  return PASTEL_COLORS[id % PASTEL_COLORS.length]
}

interface TodoItemProps {
  todo: Todo
  onToggle: (id: number) => void
  onDelete: (id: number) => void
  onEdit: (id: number, newTitle: string) => void
}

export function TodoItem({ todo, onToggle, onDelete, onEdit }: TodoItemProps) {
  const [isEditing, setIsEditing] = useState(false)
  const [editValue, setEditValue] = useState(todo.title)

  const handleSave = () => {
    if (editValue.trim()) {
      onEdit(todo.id, editValue)
      setIsEditing(false)
    }
  }

  const handleCancel = () => {
    setEditValue(todo.title)
    setIsEditing(false)
  }

  return (
    <Paper shadow="xs" p="md" radius="md" withBorder mb={10}>
      <Stack gap="xs">
        <Group justify="space-between">
          <Group style={{ flex: 1 }}>
            <Checkbox
              checked={todo.completed}
              onChange={() => onToggle(todo.id)}
              size="md"
            />

            {isEditing ? (
              <TextInput
                value={editValue}
                onChange={(e) => setEditValue(e.target.value)}
                onKeyUp={(e) => e.key === 'Enter' && handleSave()}
                style={{ flex: 1 }}
                autoFocus
              />
            ) : (
              <div style={{ flex: 1 }}>
                <Text
                  style={{
                    textDecoration: todo.completed ? 'line-through' : 'none',
                    color: todo.completed ? '#999' : '#000',
                  }}
                >
                  {todo.title}
                </Text>
                {todo.description && (
                  <Text size="sm" c="dimmed">
                    {todo.description}
                  </Text>
                )}
              </div>
            )}
          </Group>

          <Group gap={5}>
            {isEditing ? (
              <>
                <ActionIcon color="green" onClick={handleSave} variant="light">
                  <IconCheck size={18} />
                </ActionIcon>
                <ActionIcon color="gray" onClick={handleCancel} variant="light">
                  <IconX size={18} />
                </ActionIcon>
              </>
            ) : (
              <>
                <ActionIcon color="blue" onClick={() => setIsEditing(true)} variant="light">
                  <IconEdit size={18} />
                </ActionIcon>
                <ActionIcon color="red" onClick={() => onDelete(todo.id)} variant="light">
                  <IconTrash size={18} />
                </ActionIcon>
              </>
            )}
          </Group>
        </Group>

        {todo.tags && todo.tags.length > 0 && (
          <Group gap="xs" wrap="wrap" mt="xs">
            {todo.tags.map(tag => {
              const bgColor = getRandomPastelColor(tag.id)
              return (
                <div
                  key={tag.id}
                  className="tag-badge"
                  style={{
                    backgroundColor: bgColor,
                  }}
                  title={tag.description}
                >
                  {tag.name}
                </div>
              )
            })}
          </Group>
        )}
      </Stack>
    </Paper>
  )
}
