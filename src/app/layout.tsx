import type {Metadata} from 'next';
import './globals.css';
export const metadata:Metadata={title:'AI Agent Decision Playbook | All That Jazz Episode 03 | JazzHQ',description:'Do you really need an AI agent? Compare prompts, fixed workflows and agents with a transparent interactive decision guide.',robots:{index:false,follow:false},openGraph:{title:'Do you really need an AI agent? | JazzHQ',description:'Choose the simplest AI architecture that solves your problem.'}};
export default function RootLayout({children}:{children:React.ReactNode}){return <html lang="en"><body>{children}</body></html>}
