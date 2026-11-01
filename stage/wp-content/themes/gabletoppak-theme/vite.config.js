import { defineConfig } from 'vite';
import { resolve } from 'path';

export default defineConfig({
	root: __dirname,
	build: {
		outDir: 'assets/dist',
		emptyOutDir: true,
		manifest: true,
		rollupOptions: {
			input: {
				main: resolve(__dirname, 'src/js/main.js'),
			},
		},
	},
});
