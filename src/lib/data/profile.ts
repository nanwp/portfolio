// Single source for the facts recruiters look for. Mirrors the CV in static/Nanda_Wijaya_Putra_CV.pdf.

export const profile = {
	name: 'Nanda Wijaya Putra',
	title: 'Senior Backend & DevOps Engineer — Go Microservices, Payments, Infra & Observability',
	shortTitle: 'Senior Backend & DevOps Engineer',
	location: 'Jakarta, Indonesia',
	timezone: 'UTC+7',
	yearsExperience: 3,
	current: { role: 'Sr. Software Engineer', company: 'Sekolah.mu' },
	email: 'nanwp.dev@gmail.com',
	resumeUrl: '/Nanda_Wijaya_Putra_CV.pdf',
	availability: 'Open to remote roles & relocation',
	relocation: ['SG', 'JP', 'AU', 'MY', 'UK'],
	summary:
		'Senior backend and DevOps engineer who builds payment-critical Go microservices and runs the infrastructure underneath them. Owns 10 payment and billing services (gRPC, NATS, PostgreSQL) handling 10K–15K transactions a month at a nationwide EdTech platform; previously ran AWS and on-prem infrastructure (Proxmox, MikroTik, self-hosted CI/CD) for a 50+ branch pharmacy chain.',
	links: {
		github: 'https://github.com/nanwp',
		linkedin: 'https://linkedin.com/in/nandawijayaputra',
		medium: 'https://medium.com/@nanwp'
	}
} as const;

/** "Projects & Community" section of the CV. */
export const community = [
	{
		kind: 'project',
		title: 'Self-Hosted LLM Platform',
		text: 'Qwen 3.6 served on a local RTX 2060 GPU server, fronted by a 9Router AI gateway behind Nginx that routes internal apps between the self-hosted model and hosted LLM providers.'
	},
	{
		kind: 'project',
		title: 'transcript-service',
		text: 'Async transcription service in Python (FastAPI, NATS JetStream, faster-whisper) with a pluggable transcriber interface, built for local GPU Whisper inference.'
	},
	{
		kind: 'hackathon · Jun 2026',
		title: 'Datadog × AWS Hackathon Jakarta',
		text: 'Designed an AI on-call agent with closed-loop auto-remediation (Go, AWS Bedrock, Datadog, OpenTelemetry GenAI conventions).'
	},
	{
		kind: 'speaking',
		title: 'Guest Speaker, IPB University',
		text: 'Internship preparation program for Software Engineering Technology students: working as a software and DevOps engineer.'
	}
] as const;
