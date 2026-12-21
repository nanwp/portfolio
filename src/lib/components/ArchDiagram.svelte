<script lang="ts">
	import type { CaseStudy, DiagramKind } from '$lib/data/caseStudies';

	let { diagram, active = false }: { diagram: CaseStudy['diagram']; active?: boolean } = $props();

	const stroke: Record<DiagramKind, string> = {
		client: 'rgba(237,230,217,0.28)',
		service: 'rgba(255,91,31,0.7)',
		broker: 'rgba(180,196,111,0.65)',
		store: 'rgba(134,168,162,0.6)',
		infra: 'rgba(237,230,217,0.4)',
		obs: 'rgba(242,193,78,0.6)'
	};

	// node x/y are centres; edges run left → right between node edges
	const byId = $derived(Object.fromEntries(diagram.nodes.map((n) => [n.id, n])));
	const W = 62;
	const H = 20;
</script>

<svg viewBox="-4 22 330 136" class="h-auto w-full" role="img" aria-label="Architecture diagram">
	{#each diagram.edges as [from, to], i}
		{@const a = byId[from]}
		{@const b = byId[to]}
		{@const x1 = a.x + W / 2}
		{@const x2 = b.x - W / 2}
		{@const d = `M${x1} ${a.y} C ${(x1 + x2) / 2} ${a.y}, ${(x1 + x2) / 2} ${b.y}, ${x2} ${b.y}`}
		<path {d} fill="none" stroke="rgba(237,230,217,0.1)" />
		<path
			{d}
			class="flow"
			class:active
			style="animation-delay: {-i * 0.4}s"
			fill="none"
			stroke={i % 2 ? '#B4C46F' : '#FF5B1F'}
			stroke-width="1.6"
			stroke-linecap="round"
			pathLength="100"
		/>
	{/each}
	{#each diagram.nodes as n}
		<g transform="translate({n.x - W / 2} {n.y - H / 2})">
			<rect width={W} height={H} rx="4" fill="#171513" stroke={stroke[n.kind]} />
			<text x={W / 2} y={H / 2 + 3} text-anchor="middle" class="label">{n.label}</text>
		</g>
	{/each}
</svg>

<style>
	.label {
		font-family: var(--font-mono);
		font-size: 7.5px;
		fill: #cbc3b5;
	}
	/* idle diagrams don't animate: six always-running SVG animations meant a repaint every frame */
	.flow {
		stroke-dasharray: 3 97;
		opacity: 0;
		transition: opacity 0.3s;
	}
	.flow.active {
		opacity: 1;
		animation: flow 1.6s linear infinite;
	}
	@keyframes flow {
		from {
			stroke-dashoffset: 100;
		}
		to {
			stroke-dashoffset: 0;
		}
	}
	@media (prefers-reduced-motion: reduce) {
		.flow.active {
			animation: none;
			opacity: 0;
		}
	}
</style>
