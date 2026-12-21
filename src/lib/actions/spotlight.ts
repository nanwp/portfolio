/**
 * Pointer-following light (pairs with the `.spotlight` class) and an optional 3D tilt.
 * Writes CSS variables only, so pointer moves never trigger a Svelte re-render.
 * No-op on touch / coarse pointers and under prefers-reduced-motion.
 */
export function spotlight(node: HTMLElement, opts: { tilt?: number } = {}) {
	if (
		!matchMedia('(hover: hover) and (pointer: fine)').matches ||
		matchMedia('(prefers-reduced-motion: reduce)').matches
	)
		return;

	const tilt = opts.tilt ?? 0;
	const move = (e: PointerEvent) => {
		const r = node.getBoundingClientRect();
		const x = (e.clientX - r.left) / r.width;
		const y = (e.clientY - r.top) / r.height;
		node.style.setProperty('--mx', `${x * 100}%`);
		node.style.setProperty('--my', `${y * 100}%`);
		if (tilt) {
			node.style.setProperty('--rx', `${(0.5 - y) * tilt}deg`);
			node.style.setProperty('--ry', `${(x - 0.5) * tilt * 1.3}deg`);
		}
	};
	const leave = () => {
		node.style.setProperty('--rx', '0deg');
		node.style.setProperty('--ry', '0deg');
	};
	node.addEventListener('pointermove', move);
	node.addEventListener('pointerleave', leave);
	return {
		destroy() {
			node.removeEventListener('pointermove', move);
			node.removeEventListener('pointerleave', leave);
		}
	};
}
