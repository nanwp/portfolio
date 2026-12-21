<script lang="ts">
	import { profile } from '$lib/data/profile';
	import { stack } from '$lib/data/stack';

	const facts = [
		{ k: 'experience', v: `${profile.yearsExperience} yrs · Go + DevOps` },
		{ k: 'currently', v: `${profile.current.role} @ ${profile.current.company}` },
		{ k: 'based in', v: `Jakarta · ${profile.timezone}` },
		{ k: 'open to', v: 'Remote · Relocation' }
	];

	const lines = ['Payment-critical', 'Go services, and', 'the infra'];
	const ticker = stack.flatMap((g) => g.items.map((i) => i.name));
</script>

<section id="hero" data-stage="hero" class="relative flex min-h-[100svh] flex-col">
	<div class="container mx-auto flex w-full flex-1 items-center px-5 pb-12 pt-28 sm:px-6 sm:pt-32">
		<div class="w-full">
			<a
				href="#contact"
				class="fade-up mono mb-8 inline-flex max-w-full items-center gap-2.5 rounded-full border border-lichen/25 bg-lichen/[0.07] py-1.5 pl-3 pr-3.5 text-[11px] text-lichen no-underline transition-colors hover:border-lichen/50 hover:text-lichen-soft"
			>
				<span class="status-dot shrink-0"></span>
				<span>{profile.availability}</span>
			</a>

			<p class="eyebrow fade-up mb-6" style="--i: 1">Backend · DevOps · Payments · Observability</p>

			<h1
				class="display max-w-[15ch] text-[clamp(2.4rem,9.4vw,6.25rem)] text-ink"
				aria-label="Payment-critical Go services, and the infra underneath."
			>
				{#each lines as line, i}
					<span class="rise-line" aria-hidden="true"><span style="--i: {i + 1}">{line}</span></span>
				{/each}
				<span class="rise-line" aria-hidden="true"
					><span style="--i: {lines.length + 1}"><span class="marker">underneath.</span></span
					></span
				>
			</h1>

			<div class="mt-9 grid gap-10 lg:grid-cols-[minmax(0,34rem)_1fr] lg:items-end">
				<div>
					<p class="fade-up text-[1.0625rem] leading-relaxed text-ink-muted" style="--i: 6">
						I'm <span class="text-ink">{profile.name}</span>, a
						<span class="text-ink">senior backend &amp; DevOps engineer</span>. Today I own
						<span class="text-ink">10 payment &amp; billing services</span> on gRPC, NATS and
						PostgreSQL handling <span class="text-ink">10K–15K transactions a month</span>. Before
						that, AWS and on-prem infrastructure for a 50+ branch pharmacy chain.
					</p>

					<div class="fade-up mt-8 flex flex-col gap-3 sm:flex-row sm:items-center" style="--i: 7">
						<a href="#work" class="btn-signal justify-center">
							View my work
							<svg
								class="h-4 w-4"
								viewBox="0 0 24 24"
								fill="none"
								stroke="currentColor"
								stroke-width="2.2"
							>
								<path
									d="M12 5v14m0 0 6-6m-6 6-6-6"
									stroke-linecap="round"
									stroke-linejoin="round"
								/>
							</svg>
						</a>
						<a href={profile.resumeUrl} class="btn-mono justify-center" download>
							<span class="text-signal">$</span> cat resume.pdf
							<svg
								class="h-3.5 w-3.5 text-ink-muted"
								viewBox="0 0 24 24"
								fill="none"
								stroke="currentColor"
								stroke-width="2"
							>
								<path
									d="M12 4v11m0 0 4.5-4.5M12 15l-4.5-4.5M5 19h14"
									stroke-linecap="round"
									stroke-linejoin="round"
								/>
							</svg>
						</a>
					</div>
				</div>

				<!-- at-a-glance facts for recruiters -->
				<dl
					class="ticks fade-up mono grid grid-cols-2 gap-x-6 gap-y-4 p-4 text-[11px] sm:grid-cols-4 lg:grid-cols-2 lg:justify-self-end"
					style="--i: 8"
				>
					{#each facts as f}
						<div class="min-w-0">
							<dt class="text-ink-faint">{f.k}</dt>
							<dd class="mt-1 text-ink">{f.v}</dd>
						</div>
					{/each}
				</dl>
			</div>
		</div>
	</div>

	<div
		class="marquee fade-up mono border-y border-white/[0.07] bg-obsidian/60 py-3 text-[12px] text-ink-muted backdrop-blur-sm"
		style="--i: 9"
		aria-hidden="true"
	>
		<div class="marquee-track">
			{#each [0, 1] as _}
				{#each ticker as item}
					<span class="flex items-center gap-5 pr-5 whitespace-nowrap">
						{item}<span class="text-signal">/</span>
					</span>
				{/each}
			{/each}
		</div>
	</div>
</section>
