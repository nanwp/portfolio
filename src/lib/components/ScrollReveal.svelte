<script lang="ts">
	import { onMount, type Snippet } from 'svelte';

	let {
		class: className = '',
		delay = 0,
		children
	}: {
		class?: string;
		/** ms, for staggering siblings */ delay?: number;
		children: Snippet;
	} = $props();
	let el: HTMLElement;

	onMount(() => {
		const observer = new IntersectionObserver(
			(entries) => {
				entries.forEach((entry) => {
					if (entry.isIntersecting) {
						entry.target.classList.add('visible');
						observer.unobserve(entry.target);
					}
				});
			},
			{ threshold: 0.12, rootMargin: '0px 0px -60px 0px' }
		);
		observer.observe(el);
		return () => observer.disconnect();
	});
</script>

<div bind:this={el} class="reveal {className}" style:--delay="{delay}ms">
	{@render children()}
</div>
