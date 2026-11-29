/** Read site content through the course visibility gate. Draft policies remain
 * with each caller: dev previews can include drafts; production never does.
 * Keep raw astro:content reads here so secondary routes and indexes cannot
 * accidentally publish a lesson belonging to a hidden course.
 */
import { getCollection as astroGetCollection, type CollectionEntry } from 'astro:content';
import { courseVisible } from '../data/courses';

export function getCollection<C extends 'lessons'>(
  collection: C,
  filter?: (entry: CollectionEntry<'lessons'>) => boolean,
): Promise<CollectionEntry<'lessons'>[]> {
  return astroGetCollection(collection as 'lessons', (entry) =>
    courseVisible(entry.data.course) && (!filter || filter(entry)));
}
