import { Modal, Button, Group, TextInput, Stack } from '@mantine/core'
import { IconPlus, IconX, IconCheck } from '@tabler/icons-react'
import { useState } from 'react'
import type { Tag } from '../types'

// פלטת גווני פסטל עדינים - אותה כמו ב-TodoItem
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

interface TagSelectorProps {
    opened: boolean
    onClose: () => void
    allTags: Tag[]
    selectedTags: Tag[]
    onSelectTags: (tags: Tag[]) => void
    onCreateTag: (tagName: string) => Promise<Tag>
    isCreatingTag?: boolean
}

export function TagSelector({
    opened,
    onClose,
    allTags,
    selectedTags,
    onSelectTags,
    onCreateTag,
    isCreatingTag = false,
}: TagSelectorProps) {
    const [newTagName, setNewTagName] = useState('')
    const [isLoading, setIsLoading] = useState(false)

    const handleToggleTag = (tag: Tag) => {
        const isSelected = selectedTags.some(t => t.id === tag.id)
        if (isSelected) {
            onSelectTags(selectedTags.filter(t => t.id !== tag.id))
        } else {
            onSelectTags([...selectedTags, tag])
        }
    }

    const handleAddNewTag = async () => {
        if (!newTagName.trim()) return

        try {
            setIsLoading(true)
            const newTag = await onCreateTag(newTagName.trim())
            setNewTagName('')
            onSelectTags([...selectedTags, newTag])
        } finally {
            setIsLoading(false)
        }
    }

    return (
        <Modal
            opened={opened}
            onClose={onClose}
            title="בחר או הוסף תגים"
            centered
            size="sm"
        >
            <Stack gap="md">
                {/* תגים שכבר קיימים */}
                <div>
                    <div style={{ marginBottom: '10px', fontWeight: 500, fontSize: '14px' }}>
                        תגים זמינים:
                    </div>
                    <Group gap="xs" wrap="wrap">
                        {allTags.length === 0 ? (
                            <span style={{ color: '#999', fontSize: '14px' }}>אין תגים זמינים</span>
                        ) : (
                            allTags.map(tag => {
                                const bgColor = getRandomPastelColor(tag.id)
                                const isSelected = selectedTags.some(t => t.id === tag.id)
                                return (
                                    <div
                                        key={tag.id}
                                        className="tag-badge-selector"
                                        style={{
                                            backgroundColor: bgColor,
                                            cursor: 'pointer',
                                            border: isSelected ? '2px solid #333' : '2px solid transparent',
                                            transition: 'all 0.2s ease',
                                            display: 'inline-flex',
                                            alignItems: 'center',
                                            gap: '4px',
                                            paddingLeft: isSelected ? '8px' : '14px',
                                        }}
                                        onClick={() => handleToggleTag(tag)}
                                        title={tag.description}
                                    >
                                        {isSelected && (
                                            <IconCheck
                                                size={14}
                                                style={{
                                                    flexShrink: 0,
                                                }}
                                            />
                                        )}
                                        {tag.name}
                                    </div>
                                )
                            })
                        )}
                    </Group>
                </div>

                {/* הוסף תג חדש */}
                <div>
                    <div style={{ marginBottom: '10px', fontWeight: 500, fontSize: '14px' }}>
                        הוסף תג חדש:
                    </div>
                    <Group gap="xs">
                        <TextInput
                            placeholder="שם התג"
                            value={newTagName}
                            onChange={(e) => setNewTagName(e.target.value)}
                            onKeyUp={(e) => e.key === 'Enter' && handleAddNewTag()}
                            style={{ flex: 1 }}
                        />
                        <Button
                            onClick={handleAddNewTag}
                            loading={isLoading || isCreatingTag}
                            disabled={!newTagName.trim()}
                            leftSection={<IconPlus size={16} />}
                            size="sm"
                        >
                            הוסף
                        </Button>
                    </Group>
                </div>

                {/* תגים שנבחרו */}
                {selectedTags.length > 0 && (
                    <div>
                        <div style={{ marginBottom: '10px', fontWeight: 500, fontSize: '14px' }}>
                            תגים שנבחרו:
                        </div>
                        <Group gap="xs" wrap="wrap">
                            {selectedTags.map(tag => {
                                const bgColor = getRandomPastelColor(tag.id)
                                return (
                                    <div
                                        key={tag.id}
                                        className="tag-badge"
                                        style={{
                                            backgroundColor: bgColor,
                                            position: 'relative',
                                            paddingRight: '24px',
                                        }}
                                        title={tag.description}
                                    >
                                        {tag.name}
                                        <button
                                            style={{
                                                position: 'absolute',
                                                right: '4px',
                                                top: '50%',
                                                transform: 'translateY(-50%)',
                                                width: '16px',
                                                height: '16px',
                                                padding: '0',
                                                border: 'none',
                                                background: 'transparent',
                                                cursor: 'pointer',
                                                display: 'flex',
                                                alignItems: 'center',
                                                justifyContent: 'center',
                                            }}
                                            onClick={() => handleToggleTag(tag)}
                                        >
                                            <IconX size={14} />
                                        </button>
                                    </div>
                                )
                            })}
                        </Group>
                    </div>
                )}

                {/* כפתורי פעולה */}
                <Group gap="xs" justify="flex-end" mt="md">
                    <Button variant="default" onClick={onClose}>
                        ביטול
                    </Button>
                    <Button onClick={onClose}>
                        סיום
                    </Button>
                </Group>
            </Stack>
        </Modal>
    )
}
