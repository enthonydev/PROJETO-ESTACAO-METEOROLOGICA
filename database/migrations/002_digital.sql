ALTER TABLE measurements ADD COLUMN IF NOT EXISTS luminosity_dark BOOLEAN;
ALTER TABLE measurements ADD COLUMN IF NOT EXISTS rain_detected BOOLEAN;
