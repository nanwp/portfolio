<script lang="ts">
	import { LAYERS, stack, type StackGroup } from '$lib/data/stack';
	import { sceneRef } from '$lib/stores/ui.svelte';
	import { spotlight } from '$lib/actions/spotlight';
	import ScrollReveal from './ScrollReveal.svelte';

	/** Light up a core slab in the 3D scene; `L3 · signals` → index 2. */
	let activeLayer = $state<number | null>(null);
	function highlight(i: number | null) {
		activeLayer = i;
		sceneRef.current?.setLayer(i);
	}
	const layerOf = (group: StackGroup) => Number(group.layer.match(/^L(\d)/)?.[1] ?? 0) - 1;

	const accent: Record<StackGroup['accent'], { dot: string; glow: string }> = {
		signal: { dot: 'bg-signal', glow: 'rgba(255,91,31,0.13)' },
		lichen: { dot: 'bg-lichen', glow: 'rgba(180,196,111,0.12)' },
		patina: { dot: 'bg-patina', glow: 'rgba(134,168,162,0.12)' }
	};
</script>

<section id="architecture" data-stage="architecture" class="relative scroll-mt-24 py-20 sm:py-28">
	<div class="container mx-auto px-5 sm:px-6">
		<div class="grid gap-10 lg:grid-cols-12">
			<ScrollReveal class="lg:col-span-5">
				<p class="eyebrow mb-5">01 / Architecture &amp; Stack</p>
				<h2 class="section-title">Four layers, one system.</h2>
				<p class="mt-5 max-w-md leading-relaxed text-ink-muted">
					Every service I ship sits on the same mental model — the core you see breaking apart
					behind this text. Each layer has a job, a failure mode, and a signal that tells me when
					it's unhappy.
				</p>

				<ol
					class="mono mt-8 hidden space-y-px overflow-hidden rounded-lg border border-white/[0.07] text-[12px] lg:block"
				>
					{#each [...LAYERS].reverse() as layer, i}
						{@const idx = LAYERS.length - 1 - i}
						<li
							class="flex cursor-default items-center justify-between px-4 py-2.5 transition-colors {activeLayer ===
							idx
								? 'bg-signal/[0.09]'
								: 'bg-white/[0.02]'}"
							onpointerenter={() => highlight(idx)}
							onpointerleave={() => highlight(null)}
						>
							<span class={activeLayer === idx ? 'text-signal' : 'text-ink-faint'}>L{idx + 1}</span>
							<span class="text-ink">{layer}</span>
						</li>
					{/each}
				</ol>
			</ScrollReveal>
		</div>

		<!-- spacer so the exploded core has room on large screens -->
		<div class="hidden h-[16vh] lg:block"></div>

		<div class="mt-10 grid grid-cols-1 gap-3 sm:grid-cols-2 lg:mt-0 lg:grid-cols-6">
			{#each stack as group, gi (group.id)}
				{@const a = accent[group.accent]}
				<ScrollReveal class={group.span} delay={gi * 80}>
					<article
						use:spotlight={{ tilt: 5 }}
						class="bento spotlight panel group h-full p-5 sm:p-6"
						style="--glow: {a.glow}"
						data-scene-occluder
						onpointerenter={() => highlight(layerOf(group))}
						onpointerleave={() => highlight(null)}
					>
						<header class="flex items-start justify-between gap-4">
							<div>
								<p class="mono text-[10.5px] tracking-wider text-ink-faint">{group.layer}</p>
								<h3 class="mt-1.5 text-xl font-bold tracking-tight text-ink">{group.title}</h3>
							</div>
							<span class="mt-1.5 h-2 w-2 rotate-45 {a.dot}"></span>
						</header>
						<p class="mt-2 max-w-sm text-sm leading-relaxed text-ink-muted">{group.blurb}</p>

						<!-- chips on phones, labelled rows from sm up -->
						<ul
							class="mt-5 flex flex-wrap gap-1.5 sm:mt-6 sm:grid {group.id === 'backend'
								? 'sm:grid-cols-2'
								: ''}"
						>
							{#each group.items as item}
								<li
									class="flex items-center justify-between gap-3 rounded-md border border-white/[0.06] bg-black/20 px-2.5 py-1.5 transition-colors group-hover:border-white/[0.1] sm:px-3 sm:py-2"
								>
									<span class="text-[13px] text-ink sm:text-sm">{item.name}</span>
									<span class="mono hidden truncate text-[10.5px] text-ink-faint sm:inline"
										>{item.note}</span
									>
								</li>
							{/each}
						</ul>
					</article>
				</ScrollReveal>
			{/each}
		</div>
	</div>
</section>

<style>
	/* the 3D tilt (and the compositor layer it needs) exists only while hovered */
	.bento {
		transition:
			transform 0.5s var(--ease-out),
			border-color 0.3s;
	}
	.bento:hover {
		transform: perspective(900px) rotateX(var(--rx, 0deg)) rotateY(var(--ry, 0deg));
		border-color: rgba(237, 230, 217, 0.16);
		transition:
			transform 0.12s linear,
			border-color 0.3s;
	}
</style>
