import { defineShikiSetup } from '@slidev/types'

// Code-Blöcke im Catppuccin-Farbschema
export default defineShikiSetup(() => ({
  themes: { dark: 'catppuccin-mocha', light: 'catppuccin-latte' },
}))
