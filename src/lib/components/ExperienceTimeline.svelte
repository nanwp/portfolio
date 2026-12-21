<script lang="ts">
	let {
		experience,
		isLast = false,
		current = false
	}: {
		experience: {
			company: string;
			role: string;
			date: string;
			location: string;
			context?: string;
			description: string[];
			tags: string[];
		};
		isLast?: boolean;
		/** the ongoing role gets the live pulse */
		current?: boolean;
	} = $props();

	let expanded = $state(false);
	const previewCount = 3;

	// Numbers are what recruiters scan for: "95%", "5s to 100ms", "10 core payment … microservices",
	// "10,000–15,000 transactions per month", "50+ branches".
	const METRIC =
		/(\d+(?:–\d+)?\s?(?:%|ms\b|s\b|days|hours)(?: to \d+(?:–\d+)?\s?(?:ms\b|s\b|hours))?|~?\b\d[\d,]*(?:–[\d,]+)? (?:transactions|transfers) per month|\b\d+ (?:core )?payment\b[^,;(]*|\b\d+\+? (?:branches|developers|engineers)\b)/;
	const segments = (text: string) => text.split(METRIC);
</script>

<div
	class="relative ml-1.5 pb-6 pl-5 sm:ml-3 sm:pb-8 sm:pl-8 {isLast
		? ''
		: 'border-l border-white/[0.1]'}"
>
	<!-- Timeline marker -->
	<div
		class="absolute -left-[6px] top-6 z-10 h-[11px] w-[11px] rotate-45 border-2 border-obsidian {current
			? 'bg-signal'
			: 'bg-ink-faint'}"
	>
		{#if current}
			<div
				class="absolute inset-0 animate-ping bg-signal/40 motion-reduce:hidden"
				style="animation-duration: 2.4s; animation-iteration-count: 4;"
			></div>
		{/if}
	</div>

	<div class="panel p-4 transition-colors hover:border-white/[0.14] sm:ml-2 sm:p-5">
		<div class="mb-3 flex flex-col gap-1 sm:flex-row sm:items-start sm:justify-between">
			<div>
				<h3 class="text-lg font-bold tracking-tight text-ink">{experience.role}</h3>
				<p class="mono mt-0.5 text-xs text-signal-soft">{experience.company}</p>
				{#if experience.context}
					<p class="mt-1 text-xs italic text-ink-faint">{experience.context}</p>
				{/if}
			</div>
			<div class="flex items-center gap-2 mono text-[11px] text-ink-faint shrink-0">
				<span>{experience.date}</span>
				<span class="hidden sm:inline">&middot;</span>
				<span class="hidden sm:inline">{experience.location}</span>
			</div>
		</div>

		<ul class="space-y-2 text-sm text-ink-muted leading-relaxed">
			{#each expanded ? experience.description : experience.description.slice(0, previewCount) as item}
				<li class="flex gap-2">
					<span class="mt-1.5 shrink-0 text-signal/60">
						<svg class="w-3 h-3" fill="currentColor" viewBox="0 0 8 8"
							><circle cx="4" cy="4" r="3" /></svg
						>
					</span>
					<span>
						{#each segments(item) as seg, i}
							{#if i % 2}<strong class="font-medium text-ink">{seg}</strong>{:else}{seg}{/if}
						{/each}
					</span>
				</li>
			{/each}
		</ul>

		{#if experience.description.length > previewCount}
			<button
				onclick={() => (expanded = !expanded)}
				class="mt-3 text-xs mono text-ink-faint hover:text-ink transition-colors cursor-pointer"
			>
				{expanded ? 'Show less' : `Show ${experience.description.length - previewCount} more...`}
			</button>
		{/if}

		<div class="mt-3 flex flex-wrap gap-1.5">
			{#each experience.tags as tag}
				<span class="tag">{tag}</span>
			{/each}
		</div>
	</div>
</div>
