import { TextInput, Button, Group, Paper, Badge, Stack } from '@mantine/core'
import { IconPlus, IconTags, IconX } from '@tabler/icons-react'
import { useState } from 'react'
import { TagSelector } from './TagSelector'
import type { Tag } from '../types'

interface TodoFormProps {
  onAdd: (title: string, tags?: Tag[]) => void
  availableTags: Tag[]
  onCreateTag: (tagName: string) => Promise<Tag>
  isCreatingTag?: boolean
}

export function TodoForm({ onAdd, availableTags, onCreateTag, isCreatingTag = false }: TodoFormProps) {
  const [value, setValue] = useState('')
  const [selectedTags, setSelectedTags] = useState<Tag[]>([])
  const [tagSelectorOpened, setTagSelectorOpened] = useState(false)

  const handleSubmit = () => {
    if (value.trim()) {
      onAdd(value, selectedTags.length > 0 ? selectedTags : undefined)
      setValue('')
      setSelectedTags([])
    }
  }

  const handleRemoveTag = (tagId: number) => {
    setSelectedTags(selectedTags.filter(t => t.id !== tagId))
  }

  return (
    <>
      <Paper shadow="sm" p="lg" radius="md" withBorder mb={20}>
        <Stack gap="md">
          {/* קלט ראשי */}
          <Group gap="xs">
            <TextInput
              placeholder="What needs to be done?"
              value={value}
              onChange={(e) => setValue(e.target.value)}
              onKeyUp={(e) => e.key === 'Enter' && handleSubmit()}
              style={{ flex: 1 }}
              size="md"
            />
            <Button
              onClick={() => setTagSelectorOpened(true)}
              variant="light"
              leftSection={<IconTags size={18} />}
              size="md"
            >
              תגים
            </Button>
            <Button
              onClick={handleSubmit}
              leftSection={<IconPlus size={18} />}
              size="md"
            >
              Add
            </Button>
          </Group>

          {/* תגים שנבחרו */}
          {selectedTags.length > 0 && (
            <Group gap="xs" wrap="wrap">
              {selectedTags.map(tag => (
                <Badge
                  key={tag.id}
                  rightSection={
                    <button
                      style={{
                        width: '14px',
                        height: '14px',
                        paddingLeft: '2px',
                        marginLeft: '4px',
                        marginRight: '-6px',
                        border: 'none',
                        background: 'transparent',
                        cursor: 'pointer',
                      }}
                      onClick={() => handleRemoveTag(tag.id)}
                    >
                      <IconX size={14} />
                    </button>
                  }
                  variant="dot"
                >
                  {tag.name}
                </Badge>
              ))}
            </Group>
          )}
        </Stack>
      </Paper>

      {/* Tag Selector Modal */}
      <TagSelector
        opened={tagSelectorOpened}
        onClose={() => setTagSelectorOpened(false)}
        allTags={availableTags}
        selectedTags={selectedTags}
        onSelectTags={setSelectedTags}
        onCreateTag={onCreateTag}
        isCreatingTag={isCreatingTag}
      />
    </>
  )
}