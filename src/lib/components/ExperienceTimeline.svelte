<script lang="ts">
	interface Role {
		title: string;
		type: string;
		date: string;
		focus?: string;
		description: string[];
		tags: string[];
	}

	let {
		experience,
		isLast = false
	}: {
		experience: { company: string; location: string; context?: string; roles: Role[] };
		isLast?: boolean;
	} = $props();

	const previewCount = 3;
	let expanded = $state<boolean[]>([]);

	// Several roles at one company are stacked newest first, so the header shows the whole span.
	const stacked = $derived(experience.roles.length > 1);
	const span = $derived.by(() => {
		const first = experience.roles[experience.roles.length - 1].date.split('–')[0].trim();
		const last = experience.roles[0].date.split('–').at(-1)?.trim();
		return `${first} – ${last}`;
	});

	// Numbers are what recruiters scan for: "95%", "5s to 100ms", "10 payment … microservices".
	const METRIC =
		/(\d+(?:–\d+)?\s?(?:%|ms\b|s\b|days|hours)(?: to \d+(?:–\d+)?\s?(?:ms\b|s\b|hours))?|\b\d+ (?:payment|peer)\b[^,;(]*)/;
	const segments = (text: string) => text.split(METRIC);
</script>

<div class="relative pl-8 pb-8 {isLast ? '' : 'border-l border-white/[0.08]'} ml-3">
	<!-- Timeline dot -->
	<div
		class="absolute -left-[7px] top-1 w-3.5 h-3.5 rounded-full bg-cyan-glow border-[3px] border-obsidian z-10"
	>
		{#if !isLast}
			<div
				class="absolute inset-0 rounded-full bg-cyan-glow/30 animate-ping motion-reduce:hidden"
				style="animation-duration: 3s;"
			></div>
		{/if}
	</div>

	<div class="panel p-5 ml-4">
		<div class="flex flex-col sm:flex-row sm:items-start sm:justify-between gap-1">
			<div>
				<h3 class="text-base font-semibold text-white">{experience.company}</h3>
				{#if experience.context}
					<p class="mt-1 text-xs italic text-ink-faint">{experience.context}</p>
				{/if}
			</div>
			<div class="flex items-center gap-2 mono text-[11px] text-ink-faint shrink-0">
				{#if stacked}
					<span>{span}</span>
					<span class="hidden sm:inline">&middot;</span>
				{/if}
				<span class={stacked ? 'hidden sm:inline' : ''}>{experience.location}</span>
			</div>
		</div>

		{#each experience.roles as role, r}
			<div
				class="mt-4 {stacked
					? 'relative border-l border-cyan-glow/20 pl-4 before:absolute before:-left-[3.5px] before:top-1.5 before:h-1.5 before:w-1.5 before:rounded-full before:bg-cyan-glow/60'
					: ''}"
			>
				<div class="flex flex-col sm:flex-row sm:items-baseline sm:justify-between gap-1 mb-3">
					<p class="flex flex-wrap items-center gap-2">
						<span class="mono text-[13px] text-cyan-glow/90">{role.title}</span>
						<span class="tag !py-0 !text-[10px]">{role.type}</span>
					</p>
					<span class="mono text-[11px] text-ink-faint shrink-0">{role.date}</span>
				</div>
				{#if role.focus}
					<p class="-mt-2 mb-3 text-xs italic text-ink-faint">{role.focus}</p>
				{/if}

				<ul class="space-y-2 text-sm text-ink-muted leading-relaxed">
					{#each expanded[r] ? role.description : role.description.slice(0, previewCount) as item}
						<li class="flex gap-2">
							<span class="text-cyan-glow/50 mt-1.5 shrink-0">
								<svg class="w-3 h-3" fill="currentColor" viewBox="0 0 8 8"
									><circle cx="4" cy="4" r="3" /></svg
								>
							</span>
							<span>
								{#each segments(item) as seg, i}
									{#if i % 2}<strong class="font-medium text-white">{seg}</strong>{:else}{seg}{/if}
								{/each}
							</span>
						</li>
					{/each}
				</ul>

				{#if role.description.length > previewCount}
					<button
						onclick={() => (expanded[r] = !expanded[r])}
						class="mt-3 text-xs mono text-ink-faint hover:text-white transition-colors cursor-pointer"
					>
						{expanded[r] ? 'Show less' : `Show ${role.description.length - previewCount} more...`}
					</button>
				{/if}

				<div class="mt-3 flex flex-wrap gap-1.5">
					{#each role.tags as tag}
						<span class="tag">{tag}</span>
					{/each}
				</div>
			</div>
		{/each}
	</div>
</div>
