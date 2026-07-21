-- Create job_updates table for admin dashboard
CREATE TABLE IF NOT EXISTS job_updates (
  id uuid DEFAULT gen_random_uuid() PRIMARY KEY,
  title text NOT NULL,
  company text NOT NULL,
  description text NOT NULL,
  url text NOT NULL,
  tags text[],
  is_featured boolean DEFAULT false,
  created_at timestamp with time zone DEFAULT now()
);

-- Create index for faster queries
CREATE INDEX IF NOT EXISTS idx_job_updates_created_at ON job_updates(created_at DESC);
CREATE INDEX IF NOT EXISTS idx_job_updates_featured ON job_updates(is_featured) WHERE is_featured = true;
