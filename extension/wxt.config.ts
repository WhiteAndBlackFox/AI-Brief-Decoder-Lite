import { defineConfig } from 'wxt';

// See https://wxt.dev/api/config.html
export default defineConfig({
  modules: ['@wxt-dev/module-react'],
  manifest: {
    name: 'AI Brief Decoder Lite',
    description: 'Decode a client brief into structured goals, deliverables, risks and next steps',
    host_permissions: ['http://localhost:8000/*'],
  },
});
