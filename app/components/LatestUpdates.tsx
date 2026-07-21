import { supabase } from '@/lib/supabase'

interface JobUpdate {
  id: string
  title: string
  company: string
  description: string
  url: string
  tags: string[]
  is_featured: boolean
  created_at: string
}

export default async function LatestUpdates() {
  const { data: jobs } = await supabase
    .from('job_updates')
    .select('*')
    .order('is_featured', { ascending: false })
    .order('created_at', { ascending: false })
    .limit(10)

  if (!jobs || jobs.length === 0) {
    return null
  }

  return (
    <section className="py-12">
      <div className="max-w-6xl mx-auto px-4">
        <h2 className="text-2xl font-bold text-gray-900 mb-6">
          Latest Updates from Us
        </h2>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {jobs.map((job: JobUpdate) => (
            <div
              key={job.id}
              className="bg-white rounded-2xl shadow-sm border border-gray-100 p-6 hover:shadow-md transition-shadow"
            >
              <div className="flex items-start justify-between gap-2 mb-3">
                <div>
                  <h3 className="font-semibold text-gray-900 line-clamp-2">
                    {job.title}
                  </h3>
                  <p className="text-sm text-gray-600">{job.company}</p>
                </div>
                {job.is_featured && (
                  <span className="shrink-0 text-xs bg-amber-100 text-amber-700 px-2 py-1 rounded-full">
                    Featured
                  </span>
                )}
              </div>

              <p className="text-gray-700 text-sm mb-4 line-clamp-3">
                {job.description}
              </p>

              {job.tags && job.tags.length > 0 && (
                <div className="flex flex-wrap gap-2 mb-4">
                  {job.tags.map((tag: string) => (
                    <span
                      key={tag}
                      className="text-xs bg-gray-100 text-gray-600 px-2 py-1 rounded"
                    >
                      {tag}
                    </span>
                  ))}
                </div>
              )}

              <a
                href={job.url}
                target="_blank"
                rel="noopener noreferrer"
                className="inline-block w-full text-center bg-gray-900 text-white py-2.5 rounded-lg font-medium hover:bg-gray-800 transition"
              >
                Apply
              </a>

              <p className="text-xs text-gray-400 mt-3">
                Posted {new Date(job.created_at).toLocaleDateString()}
              </p>
            </div>
          ))}
        </div>
      </div>
    </section>
  )
}
