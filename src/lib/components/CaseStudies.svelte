<script lang="ts">
	import { caseStudies, type CaseStudy } from '$lib/data/caseStudies';
	import projects from '$lib/data/projects.json';
	import { sceneRef } from '$lib/stores/ui.svelte';
	import { spotlight } from '$lib/actions/spotlight';
	import ArchDiagram from './ArchDiagram.svelte';
	import ScrollReveal from './ScrollReveal.svelte';

	let hovered = $state<number | null>(null);
	let selected = $state<CaseStudy | null>(null);
	let dialog = $state<HTMLDialogElement>();

	const oss = projects.filter((p) => p.url.includes('github.com'));

	function focus(i: number | null) {
		hovered = i;
		sceneRef.current?.setFocus(i);
	}

	function openStudy(cs: CaseStudy) {
		selected = cs;
		dialog?.showModal();
	}
</script>

<section id="work" data-stage="work" class="relative scroll-mt-24 py-20 sm:py-28">
	<div class="container mx-auto px-5 sm:px-6">
		<ScrollReveal class="max-w-xl">
			<p class="eyebrow mb-5">03 / Engineering Case Studies</p>
			<h2 class="section-title">Systems, not screenshots.</h2>
			<p class="mt-5 leading-relaxed text-ink-muted">
				Each one is anchored to a node in the cluster. Open a case for the problem, the design, and
				what it changed.
			</p>
		</ScrollReveal>

		<div class="mt-12 grid gap-3 md:grid-cols-2">
			{#each caseStudies as cs, i (cs.id)}
				<ScrollReveal class={cs.featured ? 'md:col-span-2' : ''} delay={(i % 2) * 90}>
					<button
						type="button"
						use:spotlight
						class="spotlight panel group flex h-full w-full flex-col p-5 text-left transition-[border-color,transform] duration-300 hover:border-signal/40 active:scale-[0.99] sm:p-6 {cs.featured
							? 'edge-light lg:grid lg:grid-cols-[1fr_1.15fr] lg:content-start lg:gap-x-10 lg:p-8'
							: ''}"
						onpointerenter={() => focus(i)}
						onpointerleave={() => focus(null)}
						onfocus={() => focus(i)}
						onblur={() => focus(null)}
						onclick={() => openStudy(cs)}
					>
						<div class="flex items-start justify-between gap-4">
							<div>
								<p class="mono flex flex-wrap items-center gap-x-2 text-[10.5px] text-ink-faint">
									<span>node/{String(i + 1).padStart(2, '0')} · {cs.org} · {cs.period}</span>
									{#if cs.links?.length}
										<span class="flex items-center gap-1.5 text-lichen"
											><span class="status-dot"></span>live</span
										>
									{/if}
								</p>
								<h3
									class="mt-1.5 font-bold tracking-tight text-ink transition-colors group-hover:text-signal-soft {cs.featured
										? 'text-2xl sm:text-3xl'
										: 'text-xl'}"
								>
									{cs.title}
								</h3>
								{#if cs.featured}
									<p class="mt-3 max-w-md text-sm leading-relaxed text-ink-muted">{cs.summary}</p>
								{/if}
							</div>
							<span
								class="mono flex shrink-0 items-center gap-1 rounded-md border border-white/10 px-2 py-1 text-[10.5px] text-ink-muted transition-colors group-hover:border-signal group-hover:bg-signal group-hover:text-[#160c07]"
							>
								<span class="hidden sm:inline">deep dive</span><span
									class="inline-block transition-transform duration-300 group-hover:translate-x-0.5 group-hover:-translate-y-0.5"
									>↗</span
								>
							</span>
						</div>

						{#if !cs.featured}
							<p class="mt-2 text-sm leading-relaxed text-ink-muted sm:hidden">{cs.summary}</p>
						{/if}

						<!-- diagrams are too small to read inside a phone-width card; the dialog shows them -->
						<div
							class="mt-4 hidden rounded-lg border border-white/[0.05] bg-black/25 p-3 sm:block {cs.featured
								? 'lg:col-start-2 lg:row-span-3 lg:row-start-1 lg:mt-0 lg:self-center'
								: ''}"
						>
							<ArchDiagram diagram={cs.diagram} active={hovered === i} />
						</div>

						<dl class="mt-4 grid grid-cols-3 gap-2">
							{#each cs.metrics as m}
								<div>
									<dd class="mono text-sm font-semibold text-ink sm:text-base">{m.value}</dd>
									<dt class="mt-0.5 text-[11px] leading-snug text-ink-faint">{m.label}</dt>
								</div>
							{/each}
						</dl>

						<div class="mt-5 flex flex-wrap gap-1.5">
							{#each cs.tags as tag}
								<span class="tag">{tag}</span>
							{/each}
						</div>
					</button>
				</ScrollReveal>
			{/each}
		</div>

		{#if oss.length}
			<div class="mt-3 grid gap-3">
				{#each oss as p}
					<a
						href={p.url}
						target="_blank"
						rel="noopener"
						use:spotlight
						class="spotlight panel group flex flex-col gap-4 px-5 py-5 no-underline transition-colors hover:border-signal/40 sm:flex-row sm:items-center sm:justify-between sm:px-6"
					>
						<span class="min-w-0">
							<span class="mono text-[10.5px] text-ink-faint">open source · {p.subtitle}</span>
							<span class="display mt-1 block text-xl text-ink">{p.name}</span>
							<span class="mt-1.5 block max-w-2xl text-sm leading-relaxed text-ink-muted"
								>{p.description}</span
							>
						</span>
						<span class="flex shrink-0 flex-wrap items-center gap-1.5">
							{#each p.tags.filter((t) => t !== 'Open Source') as tag}
								<span class="tag">{tag}</span>
							{/each}
							<span
								class="mono ml-1 rounded-md border border-white/10 px-2 py-1 text-[10.5px] text-ink-muted transition-colors group-hover:border-signal group-hover:bg-signal group-hover:text-[#160c07]"
								>github ↗</span
							>
						</span>
					</a>
				{/each}
			</div>
		{/if}
	</div>
</section>

<dialog
	bind:this={dialog}
	onclose={() => (selected = null)}
	onclick={(e) => e.target === dialog && dialog?.close()}
	class="sheet m-auto w-[min(100%-2rem,46rem)] max-h-[88vh] overflow-y-auto overscroll-contain rounded-2xl border border-white/10 bg-slate-matte p-0 text-ink backdrop:bg-black/70 backdrop:backdrop-blur-sm"
>
	{#if selected}
		<article class="p-5 sm:p-8">
			<!-- grab handle on the phone bottom sheet -->
			<div class="mx-auto -mt-1 mb-4 h-1 w-10 rounded-full bg-white/15 sm:hidden"></div>
			<header class="flex items-start justify-between gap-4">
				<div>
					<p class="mono text-[11px] text-ink-faint">{selected.org} · {selected.period}</p>
					<h3 class="mt-1 text-2xl font-bold tracking-tight text-ink sm:text-3xl">
						{selected.title}
					</h3>
				</div>
				<button
					type="button"
					class="mono min-h-9 shrink-0 rounded-md border border-white/10 px-2.5 py-1 text-xs text-ink-muted hover:border-signal hover:text-ink"
					onclick={() => dialog?.close()}
				>
					<span class="hidden sm:inline">esc</span><span class="sm:hidden">close</span>
				</button>
			</header>

			<p class="mt-4 leading-relaxed text-ink-muted">{selected.summary}</p>

			<!-- swipeable at a legible size on phones -->
			<div
				class="-mx-5 mt-6 overflow-x-auto border-y border-white/[0.06] bg-black/30 px-5 py-4 sm:mx-0 sm:rounded-lg sm:border"
			>
				<div class="min-w-[30rem] sm:min-w-0">
					<ArchDiagram diagram={selected.diagram} active />
				</div>
			</div>

			<dl class="mt-6 grid grid-cols-3 gap-2 sm:gap-3">
				{#each selected.metrics as m}
					<div class="rounded-lg border border-white/[0.06] p-3">
						<dd class="mono text-sm font-semibold text-signal sm:text-base">{m.value}</dd>
						<dt class="mt-1 text-[11px] text-ink-faint sm:text-xs">{m.label}</dt>
					</div>
				{/each}
			</dl>

			<div class="mt-8 space-y-6 text-[15px] leading-relaxed">
				<section>
					<h4 class="eyebrow mb-2">Problem</h4>
					<p class="text-ink-muted">{selected.problem}</p>
				</section>
				<section>
					<h4 class="eyebrow mb-2">Design</h4>
					<ul class="space-y-2">
						{#each selected.approach as a}
							<li class="flex gap-3 text-ink-muted">
								<span class="mono text-signal">→</span>{a}
							</li>
						{/each}
					</ul>
				</section>
				<section>
					<h4 class="eyebrow mb-2">Outcome</h4>
					<ul class="space-y-2">
						{#each selected.outcome as o}
							<li class="flex gap-3 text-ink"><span class="mono text-lichen">✓</span>{o}</li>
						{/each}
					</ul>
				</section>
			</div>

			<div class="mt-8 flex flex-wrap items-center gap-2">
				{#each selected.tags as tag}
					<span class="tag">{tag}</span>
				{/each}
			</div>
			{#if selected.links?.length}
				<div class="mt-4 flex flex-wrap gap-2">
					{#each selected.links as l}
						<a
							href={l.href}
							class="btn-mono !h-9 text-xs"
							target={l.href.startsWith('http') ? '_blank' : undefined}
							rel="noopener">{l.label} ↗</a
						>
					{/each}
				</div>
			{/if}
		</article>
	{/if}
</dialog>
