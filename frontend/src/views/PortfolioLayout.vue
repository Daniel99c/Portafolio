<script setup>
import { ref, computed, watch } from 'vue'
import { useRoute } from 'vue-router'
import { sections } from '../data/portfolio'
import Sidebar from '../components/Sidebar.vue'
import SiteFooter from '../components/SiteFooter.vue'
import Icon from '../components/Icon.vue'

const STORAGE_KEY = 'sidebar-expanded'

const readExpanded = () => {
  try {
    return localStorage.getItem(STORAGE_KEY) !== 'false'
  } catch {
    return true
  }
}

const expanded = ref(readExpanded())

watch(expanded, (value) => {
  try {
    localStorage.setItem(STORAGE_KEY, String(value))
  } catch {
    // almacenamiento no disponible: la preferencia dura solo esta visita
  }
})

const route = useRoute()
const main = ref(null)

const position = computed(() => sections.findIndex((s) => s.id === route.name))
const prev = computed(() => sections[position.value - 1])
const next = computed(() => sections[position.value + 1])

// Tras cambiar de sección, lleva el foco al título (teclado y lectores de pantalla).
// En la primera carga no se mueve el foco.
let firstLoad = true
const onAfterEnter = () => {
  if (firstLoad) {
    firstLoad = false
    return
  }
  main.value?.querySelector('h1')?.focus({ preventScroll: true })
}
</script>

<template>
  <div class="relative min-h-svh bg-bg">
    <Sidebar :expanded="expanded" @toggle="expanded = !expanded" />

    <!-- Fondo decorativo del área de contenido -->
    <div aria-hidden="true" class="pointer-events-none fixed inset-0 overflow-hidden">
      <!-- Brillos suaves -->
      <div class="glow -top-40 -right-32 h-[34rem] w-[34rem] bg-accent/15"></div>
      <div class="glow -bottom-48 left-[10%] h-[30rem] w-[30rem] bg-accent/10 [animation-delay:-11s] lg:left-[25%]"></div>

      <!-- Retícula arriba a la derecha -->
      <div
        class="grid-pattern absolute inset-0 opacity-70
               mask-[radial-gradient(ellipse_75%_60%_at_85%_0%,black,transparent)]"
      ></div>

      <!-- Puntos abajo a la izquierda -->
      <div
        class="dot-pattern absolute inset-0 opacity-60
               mask-[radial-gradient(ellipse_55%_45%_at_20%_100%,black,transparent)]"
      ></div>

      <!-- Círculos concéntricos con órbitas, arriba a la derecha -->
      <svg
        class="absolute -top-56 -right-56 h-[42rem] w-[42rem] opacity-80"
        viewBox="0 0 600 600"
        fill="none"
      >
        <g stroke="var(--line-strong)" stroke-width="1">
          <circle cx="300" cy="300" r="90" />
          <circle cx="300" cy="300" r="150" />
          <circle cx="300" cy="300" r="210" />
          <circle cx="300" cy="300" r="270" />
        </g>
        <!-- Anillo punteado que gira -->
        <g class="orbit" style="--orbit-duration: 90s">
          <circle cx="300" cy="300" r="180" stroke="var(--accent)" stroke-opacity="0.45" stroke-dasharray="2 10" />
        </g>
        <!-- Puntos que orbitan -->
        <g class="orbit" style="--orbit-duration: 40s">
          <circle cx="300" cy="300" r="150" stroke="transparent" />
          <circle cx="450" cy="300" r="4" fill="var(--accent)" />
        </g>
        <g class="orbit" style="--orbit-duration: 70s; animation-direction: reverse">
          <circle cx="300" cy="300" r="270" stroke="transparent" />
          <circle cx="300" cy="570" r="3" fill="var(--accent)" fill-opacity="0.7" />
        </g>
      </svg>

      <!-- Rayas diagonales, abajo a la derecha -->
      <div
        class="stripes absolute right-0 bottom-0 h-72 w-96 opacity-50
               mask-[radial-gradient(ellipse_at_100%_100%,black,transparent_70%)]"
      ></div>

      <!-- Marcas "+" de plano técnico -->
      <svg class="absolute top-[38%] right-[8%] h-4 w-4 text-accent/50" viewBox="0 0 16 16">
        <path d="M8 0v16M0 8h16" stroke="currentColor" stroke-width="1.5" />
      </svg>
      <svg class="absolute top-[70%] right-[22%] hidden h-3 w-3 text-line-strong lg:block" viewBox="0 0 16 16">
        <path d="M8 0v16M0 8h16" stroke="currentColor" stroke-width="1.5" />
      </svg>
      <svg class="absolute top-[22%] left-[45%] hidden h-3 w-3 text-accent/40 lg:block" viewBox="0 0 16 16">
        <path d="M8 0v16M0 8h16" stroke="currentColor" stroke-width="1.5" />
      </svg>
      <svg class="absolute bottom-[18%] left-[30%] hidden h-4 w-4 text-line-strong lg:block" viewBox="0 0 16 16">
        <path d="M8 0v16M0 8h16" stroke="currentColor" stroke-width="1.5" />
      </svg>
    </div>

    <div class="relative transition-[padding] duration-300 ease-out" :class="expanded ? 'lg:pl-72' : 'lg:pl-20'">
      <main id="contenido" ref="main" tabindex="-1" class="focus:outline-none">
        <div class="mx-auto max-w-5xl px-5 py-12 md:px-10 md:py-16">
          <router-view v-slot="{ Component, route: current }">
            <Transition name="page" mode="out-in" @after-enter="onAfterEnter">
              <component :is="Component" :key="current.name" />
            </Transition>
          </router-view>

          <!-- Navegación anterior / siguiente -->
          <nav v-if="position > -1" class="mt-16 grid gap-3 border-t border-line pt-8 sm:grid-cols-2" aria-label="Sección anterior y siguiente">
            <router-link
              v-if="prev"
              :to="{ name: prev.id }"
              class="card group flex flex-col gap-1 p-4 transition-colors hover:border-accent"
            >
              <span class="eyebrow">← Anterior</span>
              <span class="font-semibold text-ink group-hover:text-accent">{{ prev.label }}</span>
            </router-link>
            <span v-else aria-hidden="true" class="hidden sm:block"></span>

            <router-link
              v-if="next"
              :to="{ name: next.id }"
              class="card group flex flex-col gap-1 p-4 text-right transition-colors hover:border-accent"
            >
              <span class="eyebrow">Siguiente →</span>
              <span class="font-semibold text-ink group-hover:text-accent">{{ next.label }}</span>
            </router-link>
            <router-link
              v-else
              to="/"
              class="card group flex items-center justify-end gap-2 p-4 font-semibold text-ink transition-colors hover:border-accent hover:text-accent"
            >
              Volver a la portada
              <Icon name="arrowRight" class="h-4 w-4" />
            </router-link>
          </nav>
        </div>
      </main>

      <SiteFooter />
    </div>
  </div>
</template>
