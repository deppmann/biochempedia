/* /hop-of-the-day/<i>.json: one Side Hop for the homepage's "Side Hop of the day" card.
   The list and its order: src/components/home/side-hop-day.ts. Kept for pages built before 2026-12-16 and for a
   subject with no cards of its own; the homepage now reads /hop-of-the-day/<subject>/<i>.json. */
import type { APIRoute, GetStaticPaths } from 'astro';
import { dayHops } from '../../components/home/side-hop-day';

export const getStaticPaths: GetStaticPaths = async () => (await dayHops()).map((h) => ({ params: { i: String(h.i) }, props: { h } }));

export const GET: APIRoute = ({ props }) => new Response(JSON.stringify(props.h), { headers: { 'Content-Type': 'application/json; charset=utf-8' } });
