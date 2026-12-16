/* /hop-of-the-day/<subject>/<i>.json: card i of one subject's Side Hops for the homepage's "Side Hops of the day"
   (2026-12-16; the carousel follows the subject switch). Lists and order: src/components/home/side-hop-day.ts. */
import type { APIRoute, GetStaticPaths } from 'astro';
import { poolsWithCards } from '../../../components/home/side-hop-day';

export const getStaticPaths: GetStaticPaths = async () =>
  (await poolsWithCards()).flatMap((p) => p.hops.map((h) => ({ params: { subject: p.key, i: String(h.i) }, props: { h } })));

export const GET: APIRoute = ({ props }) => new Response(JSON.stringify(props.h), { headers: { 'Content-Type': 'application/json; charset=utf-8' } });
