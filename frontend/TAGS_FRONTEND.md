# Frontend - Tags Integration

## Overview

The frontend has been updated to support the new Tags system. Users can now:
- View tags on each todo item
- Select existing tags when creating/editing todos
- Create new tags on the fly
- Remove tags from todos

## Updated Components

### TodoItem Component
- Displays tags as badges for each todo
- Shows tag name with tooltip description
- Styled with blue background for visual distinction

### New: TagSelector Component
- Displays available tags
- Allows selecting/deselecting multiple tags
- Can create new tags inline
- Shows selected tags with remove button

### Updated: Types
- `Todo` now includes optional `tags` array
- New `Tag` type with `id`, `name`, and optional `description`

## Updated Hooks

### useTags Hook
New custom hook for managing tags state:
- `tags` - array of all available tags
- `loading` - boolean for loading state
- `error` - error message if any
- `fetchTags()` - manually refresh tags
- `createTag()` - create new tag
- `updateTag()` - update existing tag
- `deleteTag()` - delete tag

## Updated Services

### todoApi
Added methods:
- `addTag(todoId, tagId)` - associate tag with todo
- `removeTag(todoId, tagId)` - remove tag from todo

### tagApi
New API service with methods:
- `getAll()` - get all tags
- `getById(id)` - get specific tag
- `create(tag)` - create new tag
- `update(id, tag)` - update tag
- `delete(id)` - delete tag

## Usage Examples

### In a Component

```tsx
import { useTodos, useTags } from '../hooks'
import { TagSelector } from '../components'

export function MyTodoApp() {
  const { todos } = useTodos()
  const { tags } = useTags()
  const [selectedTags, setSelectedTags] = useState([])

  return (
    <div>
      <TagSelector
        selectedTags={selectedTags}
        onTagsChange={setSelectedTags}
      />

      {todos.map(todo => (
        <TodoItem
          key={todo.id}
          todo={todo}
          // ...
        />
      ))}
    </div>
  )
}
```

### Creating Todo with Tags

```tsx
const handleCreateTodo = async (title: string) => {
  const todo = await todoApi.create({ title, tags: selectedTags })
  // Or add tags after creation:
  for (const tag of selectedTags) {
    await todoApi.addTag(todo.id, tag.id)
  }
}
```

## Styling

Tags are styled with:
- Light blue background (`#e7f5ff`)
- Blue text (`#1c7ed6`)
- Rounded corners (16px border-radius)
- Small font size (12px)
- Padding for readability

You can customize the styling in `TodoItem.tsx`:

```tsx
style={{
  backgroundColor: '#e7f5ff',      // Change background color
  color: '#1c7ed6',               // Change text color
  padding: '4px 12px',            // Change padding
  borderRadius: '16px',           // Change border radius
  fontSize: '12px',               // Change font size
}}
```

## Integration Points

### With TodoList Component
The `TodoList` component already displays `TodoItem` components, which now show tags automatically.

### With TodoForm Component
Can be extended to include `TagSelector` for creating todos with tags.

### With Mantine UI
All components use Mantine UI components for consistency:
- `Paper` for card layout
- `Group` for alignment
- `Stack` for vertical stacking
- `ActionIcon` for buttons
- `TextInput` for forms

## Type Safety

All new features maintain TypeScript type safety:
```typescript
// Tag type
type Tag = {
  id: number
  name: string
  description?: string
}

// Todo type (updated)
type Todo = {
  id: number
  title: string
  description?: string
  completed: boolean
  tags?: Tag[]      // New field
}
```

## Error Handling

All API calls in hooks include error handling:
- Errors are captured and stored in `error` state
- Async operations are wrapped in try-catch
- User-friendly error messages

## Performance Considerations

- Tags are fetched once on component mount (in `useTags` hook)
- Component re-renders only when tags actually change
- Tag data is cached in component state
- No unnecessary re-fetches

## Future Enhancements

1. **Tag Filtering**
   - Filter todos by selected tags
   - Multiple tag combinations

2. **Tag Colors**
   - Assign colors to tags
   - Visual distinction between tag types

3. **Tag Suggestions**
   - Suggest tags based on todo title
   - Machine learning integration

4. **Tag Analytics**
   - Show tag usage statistics
   - Most used tags visualization

5. **Tag Management UI**
   - Separate page for managing all tags
   - Bulk tag operations

## Troubleshooting

### Tags not showing
- Ensure backend is running and migration has been applied
- Check browser console for API errors
- Verify `/tags` endpoint returns data

### Can't create tags
- Check that tagApi is properly imported
- Verify backend `/tags` POST endpoint works
- Check network tab for errors

### Tags not saving to todo
- Verify `addTag` endpoint is working
- Check that tag and todo IDs are correct
- Look for database constraint errors in backend

## Next Steps

1. Update `TodoForm` to include `TagSelector`
2. Add tag filtering to `TodoList`
3. Create tag management page
4. Add tag colors/categories
5. Implement tag search functionality
