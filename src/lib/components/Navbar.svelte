<script lang="ts">
	import { ui } from '$lib/stores/ui.svelte';
	import { profile } from '$lib/data/profile';

	const links = [
		{ href: '/#architecture', label: 'Architecture' },
		{ href: '/#telemetry', label: 'Telemetry' },
		{ href: '/#work', label: 'Work' },
		{ href: '/#experience', label: 'Experience' },
		{ href: '/blog', label: 'Blog' },
		{ href: '/#contact', label: 'Contact' }
	];

	let scrolled = $state(false);
	let open = $state(false);

	$effect(() => {
		document.documentElement.style.overflow = open ? 'hidden' : '';
	});

	function onKey(e: KeyboardEvent) {
		if (e.key === 'Escape') open = false;
	}
</script>

<svelte:window onscroll={() => (scrolled = window.scrollY > 24)} onkeydown={onKey} />

<header class="fixed inset-x-0 top-3 z-50 flex justify-center px-3 sm:top-4 sm:px-4">
	<nav
		class="relative flex w-full max-w-5xl items-center justify-between gap-2 overflow-hidden rounded-xl border border-white/[0.08] py-1.5 pl-4 pr-1.5 backdrop-blur-md transition-colors duration-300 {scrolled ||
		open
			? 'bg-obsidian/85'
			: 'bg-obsidian/40'}"
		aria-label="Primary"
	>
		<a href="/" class="flex min-w-0 items-center gap-2.5 text-ink no-underline hover:text-ink">
			<span class="display text-[15px] !leading-none"
				>nanwp<span class="text-signal">.</span>com</span
			>
			<span class="hidden items-center gap-1.5 border-l border-white/10 pl-2.5 lg:flex">
				<span class="status-dot"></span>
				<span class="mono whitespace-nowrap text-[10.5px] text-ink-muted">all systems nominal</span>
			</span>
		</a>

		<div class="flex items-center gap-0.5">
			{#each links as link}
				<a
					href={link.href}
					class="hidden rounded-md px-3 py-1.5 text-[13px] font-medium text-ink-muted no-underline transition-colors hover:bg-white/[0.05] hover:text-ink md:block"
				>
					{link.label}
				</a>
			{/each}
			<a
				href={profile.resumeUrl}
				download
				class="ml-1 hidden rounded-md bg-signal px-3 py-1.5 text-[12px] font-semibold text-[#160c07] no-underline transition-colors hover:bg-ink hover:text-[#160c07] sm:block"
			>
				Resume ↓
			</a>
			<button
				type="button"
				onclick={() => (ui.paletteOpen = true)}
				class="ml-1 hidden items-center gap-2 rounded-md border border-white/10 bg-white/[0.03] px-2.5 py-1.5 text-[12px] text-ink-muted transition-colors hover:border-white/20 hover:text-ink md:flex"
				aria-label="Open command palette"
			>
				<span class="mono">⌘K</span>
			</button>
			<button
				type="button"
				onclick={() => (open = !open)}
				class="flex h-10 w-10 items-center justify-center rounded-md text-ink md:hidden"
				aria-expanded={open}
				aria-controls="mobile-menu"
				aria-label={open ? 'Close menu' : 'Open menu'}
			>
				<span class="burger" class:open aria-hidden="true"><span></span><span></span></span>
			</button>
		</div>

		<span
			class="scroll-progress pointer-events-none absolute inset-x-0 bottom-0 h-px bg-signal"
			aria-hidden="true"
		></span>
	</nav>
</header>

{#if open}
	<div
		id="mobile-menu"
		class="menu fixed inset-0 z-40 flex flex-col bg-obsidian/95 px-5 pb-8 pt-24 backdrop-blur-lg md:hidden"
	>
		<p class="eyebrow mb-6">Navigate</p>
		<ul class="flex flex-col">
			{#each links as link, i}
				<li class="menu-item border-b border-white/[0.07]" style="--i: {i}">
					<a
						href={link.href}
						onclick={() => (open = false)}
						class="display flex items-baseline justify-between py-4 text-[2.1rem] text-ink no-underline hover:text-signal"
					>
						{link.label}
						<span class="mono text-[11px] font-normal tracking-normal text-ink-faint">0{i + 1}</span
						>
					</a>
				</li>
			{/each}
		</ul>
		<div class="menu-item mt-auto flex flex-col gap-3" style="--i: {links.length}">
			<a href={profile.resumeUrl} download class="btn-signal justify-center">Download resume ↓</a>
			<button
				type="button"
				class="btn-mono justify-center"
				onclick={() => {
					open = false;
					ui.paletteOpen = true;
				}}
			>
				<span class="text-signal">❯</span> command palette
			</button>
		</div>
	</div>
{/if}

<style>
	.burger {
		position: relative;
		display: block;
		width: 20px;
		height: 12px;
	}
	.burger span {
		position: absolute;
		left: 0;
		width: 100%;
		height: 2px;
		background: currentColor;
		transition:
			transform 0.4s var(--ease-out),
			top 0.4s var(--ease-out);
	}
	.burger span:first-child {
		top: 0;
	}
	.burger span:last-child {
		top: 10px;
	}
	.burger.open span:first-child {
		top: 5px;
		transform: rotate(45deg);
	}
	.burger.open span:last-child {
		top: 5px;
		transform: rotate(-45deg);
	}

	.menu {
		animation: menu-in 0.35s ease both;
	}
	.menu-item {
		animation: item-in 0.6s var(--ease-out) both;
		animation-delay: calc(var(--i) * 55ms + 80ms);
	}
	@keyframes menu-in {
		from {
			opacity: 0;
		}
	}
	@keyframes item-in {
		from {
			opacity: 0;
			transform: translateY(18px);
		}
	}
	@media (prefers-reduced-motion: reduce) {
		.menu,
		.menu-item {
			animation: none;
		}
	}
</style>
