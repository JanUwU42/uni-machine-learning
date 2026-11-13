<!-- Abbildung in beiden Farbschemata: public/bilder_hell/ (hell) und public/bilder/ (dunkel).
     Welche sichtbar ist, entscheidet style.css über die Klasse "dark" am html-Element. -->
<script setup>
defineOptions({ inheritAttrs: false })
defineProps({ name: { type: String, required: true } })
</script>

<template>
  <img :src="`/bilder_hell/${name}.png`" class="bild-hell" v-bind="$attrs" />
  <img :src="`/bilder/${name}.png`" class="bild-dunkel" v-bind="$attrs" />
</template>
