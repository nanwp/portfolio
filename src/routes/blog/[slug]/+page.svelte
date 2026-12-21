<script lang="ts">
	import BlogCard from '$lib/components/BlogCard.svelte';
	import ScrollReveal from '$lib/components/ScrollReveal.svelte';

	let { data } = $props();
	let copied = $state(false);

	const blog = data.blog;
	const related = data.related;

	function formatDate(dateStr: string): string {
		return new Date(dateStr).toLocaleDateString('en-US', {
			year: 'numeric',
			month: 'long',
			day: 'numeric'
		});
	}

	function readingTime(html: string): number {
		const text = html.replace(/<[^>]*>/g, '');
		const words = text.split(/\s+/).length;
		return Math.max(1, Math.ceil(words / 200));
	}

	async function copyLink() {
		await navigator.clipboard.writeText(window.location.href);
		copied = true;
		setTimeout(() => (copied = false), 2000);
	}
</script>

<svelte:head>
	<title>{blog.title} — Nanda Wijaya Putra</title>
	<meta name="description" content={blog.excerpt} />
	<meta property="og:type" content="article" />
	<meta property="og:title" content={blog.title} />
	<meta property="og:description" content={blog.excerpt} />
	<meta property="og:image" content="https://nanwp.com/og.png" />
	<meta property="og:image:width" content="1200" />
	<meta property="og:image:height" content="630" />
	<meta name="twitter:card" content="summary_large_image" />
	<meta name="twitter:image" content="https://nanwp.com/og.png" />
</svelte:head>

<article class="relative">
	<div class="container relative mx-auto px-5 pb-20 pt-28 sm:px-6 sm:pt-32">
		<!-- Back link -->
		<ScrollReveal>
			<a
				href="/blog"
				class="mono mb-10 inline-flex items-center gap-2 text-sm text-ink-muted no-underline hover:text-signal"
			>
				<svg class="w-4 h-4" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2">
					<path
						stroke-linecap="round"
						stroke-linejoin="round"
						d="M10.5 19.5L3 12m0 0l7.5-7.5M3 12h18"
					/>
				</svg>
				Back to blog
			</a>
		</ScrollReveal>

		<!-- Header -->
		<ScrollReveal>
			<header class="max-w-3xl mx-auto mb-12">
				<div class="flex flex-wrap gap-2 mb-4">
					{#each blog.tags as tag}
						<span class="badge-primary text-[10px]">{tag}</span>
					{/each}
				</div>

				<h1 class="display mb-6 text-[clamp(2.1rem,6vw,3.75rem)] text-ink">
					{blog.title}
				</h1>

				<div class="mono flex flex-wrap items-center gap-x-4 gap-y-2 text-xs text-ink-faint">
					<div class="flex items-center gap-2">
						<div
							class="display flex h-8 w-8 items-center justify-center rounded-md bg-signal text-sm text-[#160c07]"
						>
							N
						</div>
						<span class="text-ink-muted">Nanda Wijaya Putra</span>
					</div>
					<span>&middot;</span>
					<time>{formatDate(blog.date)}</time>
					<span>&middot;</span>
					<span>{readingTime(blog.content)} min read</span>
				</div>
			</header>
		</ScrollReveal>

		<!-- Content -->
		<ScrollReveal>
			<div class="max-w-3xl mx-auto">
				<div class="prose-custom">
					{@html blog.content}
				</div>
			</div>
		</ScrollReveal>

		<!-- Share / actions -->
		<ScrollReveal>
			<div class="mx-auto mt-12 max-w-3xl border-t border-white/[0.07] pt-8">
				<div class="flex flex-wrap items-center justify-between gap-4">
					<div class="flex flex-wrap gap-2">
						{#each blog.tags as tag}
							<a
								href="/blog?tag={tag}"
								class="badge text-[10px] no-underline hover:border-signal/50 hover:text-ink"
								>{tag}</a
							>
						{/each}
					</div>
					<button type="button" onclick={copyLink} class="btn-ghost text-xs cursor-pointer">
						{#if copied}
							<svg
								class="h-4 w-4 text-lichen"
								fill="none"
								viewBox="0 0 24 24"
								stroke="currentColor"
								stroke-width="2"
							>
								<path stroke-linecap="round" stroke-linejoin="round" d="M4.5 12.75l6 6 9-13.5" />
							</svg>
							Copied!
						{:else}
							<svg
								class="w-4 h-4"
								fill="none"
								viewBox="0 0 24 24"
								stroke="currentColor"
								stroke-width="2"
							>
								<path
									stroke-linecap="round"
									stroke-linejoin="round"
									d="M13.19 8.688a4.5 4.5 0 011.242 7.244l-4.5 4.5a4.5 4.5 0 01-6.364-6.364l1.757-1.757m9.86-4.758a4.5 4.5 0 00-1.242-7.244l-4.5-4.5a4.5 4.5 0 00-6.364 6.364L4.5 8.688"
								/>
							</svg>
							Copy link
						{/if}
					</button>
				</div>
			</div>
		</ScrollReveal>

		<!-- Related posts -->
		{#if related.length > 0}
			<ScrollReveal>
				<div class="max-w-3xl mx-auto mt-16">
					<h2 class="mb-6 text-2xl font-bold tracking-tight text-ink">Related posts</h2>
					<div class="grid grid-cols-1 md:grid-cols-2 gap-4">
						{#each related as post}
							<BlogCard blog={post} />
						{/each}
					</div>
				</div>
			</ScrollReveal>
		{/if}
	</div>
</article>
