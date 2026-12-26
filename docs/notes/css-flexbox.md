# CSS Flexbox

```css
.row {
  display: flex;
  gap: 1rem;
  align-items: center;
  justify-content: space-between;
}
```

- `justify-content` works along the main axis, `align-items` across it.
- `flex-wrap: wrap` lets items flow to the next line on small screens.
- `gap` replaces margin hacks between items.

Flexbox is for one-dimensional layout; grid is for two.
