<script setup>
import { ref, onMounted, onUnmounted, nextTick } from 'vue'

const logs = ref([])
const isConnected = ref(false)
const logContainer = ref(null)
let socket = null

// Color mapping for different log levels
const getLevelClass = (level) => {
  switch (level) {
    case 'ERROR': return 'text-red-500 font-bold'
    case 'CRITICAL': return 'text-red-600 font-black bg-red-100/10'
    case 'WARNING': return 'text-yellow-400'
    case 'DEBUG': return 'text-blue-400'
    default: return 'text-green-400' // INFO
  }
}

const connectWebSocket = () => {
  // Connect to the Django Channels WebSocket
  socket = new WebSocket('ws://127.0.0.1:8000/ws/logs/')

  socket.onopen = () => {
    isConnected.value = true
    console.log("Connected to LogSentinel Core")
    // Push a system message locally
    logs.value.push({
        id: Date.now(),
        timestamp: new Date().toLocaleTimeString(),
        server: 'SYSTEM',
        level: 'INFO',
        source: 'Client',
        message: 'Connection established with Sentinel Core.'
    })
  }

  socket.onmessage = (event) => {
    const data = JSON.parse(event.data)
    logs.value.push(data)
    
    // Keep memory clean: only keep last 500 logs
    if (logs.value.length > 500) {
        logs.value.shift()
    }

    // Auto-scroll to bottom
    nextTick(() => {
        if (logContainer.value) {
            logContainer.value.scrollTop = logContainer.value.scrollHeight
        }
    })
  }

  socket.onclose = () => {
    isConnected.value = false
    console.log("Disconnected. Retrying in 3s...")
    setTimeout(connectWebSocket, 3000)
  }
}

onMounted(() => {
  connectWebSocket()
})

onUnmounted(() => {
  if (socket) socket.close()
})
</script>

<template>
  <div class="p-6 max-w-6xl mx-auto h-screen flex flex-col">
    <!-- Header -->
    <div class="flex justify-between items-center mb-4 border-b border-slate-700 pb-4">
        <div>
            <h1 class="text-2xl font-bold tracking-tight text-white">LogSentinel <span class="text-xs align-top text-slate-500">v1.0</span></h1>
            <p class="text-slate-400 text-sm">Distributed Infrastructure Monitoring</p>
        </div>
        <div class="flex items-center space-x-2">
            <span class="text-sm font-mono text-slate-400">STATUS:</span>
            <span 
                class="px-2 py-1 rounded text-xs font-bold"
                :class="isConnected ? 'bg-green-500/20 text-green-400' : 'bg-red-500/20 text-red-400'"
            >
                {{ isConnected ? 'LIVE STREAM' : 'OFFLINE' }}
            </span>
        </div>
    </div>

    <!-- Terminal Window -->
    <div 
        ref="logContainer"
        class="flex-1 bg-slate-900 border border-slate-700 rounded-lg shadow-2xl overflow-y-auto font-mono text-sm p-4 custom-scrollbar"
    >
        <div v-if="logs.length === 0" class="text-slate-600 text-center mt-20">
            Waiting for incoming data streams...
        </div>

        <div 
            v-for="log in logs" 
            :key="log.id" 
            class="mb-1 hover:bg-slate-800/50 p-0.5 rounded transition-colors flex space-x-3"
        >
            <span class="text-slate-500 shrink-0">[{{ log.timestamp }}]</span>
            <span class="text-purple-400 w-24 shrink-0 truncate">{{ log.server }}</span>
            <span class="w-20 shrink-0" :class="getLevelClass(log.level)">{{ log.level }}</span>
            <span class="text-cyan-600 w-24 shrink-0 truncate">[{{ log.source }}]</span>
            <span class="text-slate-300 break-all">{{ log.message }}</span>
        </div>
    </div>
  </div>
</template>

<style scoped>
/* Custom scrollbar for Webkit/Blink */
.custom-scrollbar::-webkit-scrollbar {
  width: 8px;
}
.custom-scrollbar::-webkit-scrollbar-track {
  background: #0f172a; 
}
.custom-scrollbar::-webkit-scrollbar-thumb {
  background: #334155; 
  border-radius: 4px;
}
.custom-scrollbar::-webkit-scrollbar-thumb:hover {
  background: #475569; 
}
</style>
