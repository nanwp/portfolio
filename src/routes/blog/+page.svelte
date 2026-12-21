<script lang="ts">
	import { goto } from '$app/navigation';
	import { page } from '$app/stores';
	import BlogCard from '$lib/components/BlogCard.svelte';
	import ScrollReveal from '$lib/components/ScrollReveal.svelte';

	let { data } = $props();

	let search = $state('');

	const activeTag = $derived($page.url.searchParams.get('tag') ?? '');

	const allTags = [...new Set(data.posts.flatMap((b) => b.tags))].sort();

	const filtered = $derived(
		data.posts.filter((b) => {
			const matchSearch =
				!search ||
				b.title.toLowerCase().includes(search.toLowerCase()) ||
				b.excerpt.toLowerCase().includes(search.toLowerCase());
			const matchTag = !activeTag || b.tags.includes(activeTag);
			return matchSearch && matchTag;
		})
	);

	function setTag(tag: string) {
		const u = new URL($page.url.href);
		if (tag) u.searchParams.set('tag', tag);
		else u.searchParams.delete('tag');
		goto(`${u.pathname}${u.search}`, { replaceState: true, keepFocus: true, noScroll: true });
	}

	function toggleTag(tag: string) {
		setTag(activeTag === tag ? '' : tag);
	}
</script>

<svelte:head>
	<title>Blog — Nanda Wijaya Putra</title>
	<meta
		name="description"
		content="Writings on software engineering, backend development, and cloud architecture."
	/>
</svelte:head>

<section class="relative overflow-hidden">
	<div class="container relative mx-auto px-5 pb-16 pt-32 sm:px-6 sm:pt-36">
		<ScrollReveal>
			<div class="mb-12 max-w-2xl">
				<p class="eyebrow mb-5">/blog</p>
				<h1 class="display text-[clamp(2.75rem,9vw,5.5rem)] text-ink">
					Notes from <span class="marker">production.</span>
				</h1>
				<p class="mt-5 text-lg text-ink-muted">
					Thoughts, tutorials, and lessons learned from building production systems.
				</p>
			</div>
		</ScrollReveal>

		<ScrollReveal>
			<div class="mb-6 max-w-2xl">
				<div class="relative">
					<svg
						class="absolute left-4 top-1/2 h-4 w-4 -translate-y-1/2 text-ink-faint"
						fill="none"
						viewBox="0 0 24 24"
						stroke="currentColor"
						stroke-width="2"
					>
						<path
							stroke-linecap="round"
							stroke-linejoin="round"
							d="M21 21l-5.197-5.197m0 0A7.5 7.5 0 105.196 5.196a7.5 7.5 0 0010.607 10.607z"
						/>
					</svg>
					<input
						type="text"
						placeholder="Search articles..."
						bind:value={search}
						class="mono w-full rounded-lg border border-white/[0.1] bg-white/[0.03] py-3 pl-11 pr-4 text-sm text-ink transition-colors placeholder:text-ink-faint focus:border-signal/60 focus:outline-none focus:ring-0"
					/>
				</div>
			</div>
		</ScrollReveal>

		<ScrollReveal>
			<div class="mb-12 flex flex-wrap gap-2">
				<button
					type="button"
					onclick={() => setTag('')}
					class="badge min-h-8 cursor-pointer px-3 transition-colors {!activeTag
						? 'border-signal/50 bg-signal/10 text-signal-soft'
						: 'hover:border-white/20 hover:text-ink'}"
				>
					All
				</button>
				{#each allTags as tag}
					<button
						type="button"
						onclick={() => toggleTag(tag)}
						class="badge min-h-8 cursor-pointer px-3 transition-colors {activeTag === tag
							? 'border-signal/50 bg-signal/10 text-signal-soft'
							: 'hover:border-white/20 hover:text-ink'}"
					>
						{tag}
					</button>
				{/each}
			</div>
		</ScrollReveal>

		{#if filtered.length === 0}
			<div class="text-center py-20">
				<p class="text-lg text-ink-muted">No articles found.</p>
				<button
					type="button"
					onclick={() => {
						search = '';
						setTag('');
					}}
					class="btn-ghost text-sm mt-4"
				>
					Clear filters
				</button>
			</div>
		{:else}
			<div class="grid grid-cols-1 gap-3 md:grid-cols-2 lg:grid-cols-3">
				{#each filtered as blog, i}
					<ScrollReveal class="h-full" delay={(i % 3) * 80}>
						<BlogCard {blog} />
					</ScrollReveal>
				{/each}
			</div>
		{/if}
	</div>
</section>
