-- One row per devotional file in content/devotionals.
CREATE TABLE devotionals (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    -- The source .md file, so importing it again updates this row instead of adding a copy.
    file_name text NOT NULL UNIQUE,
    -- Empty when the Pastor gave no date. Postgres allows many empty values in a unique column.
    date date UNIQUE,
    title text NOT NULL,
    series text NOT NULL,
    author text NOT NULL,
    key_verse_reference text NOT NULL,
    key_verse_translation text NOT NULL,
    key_verse_text text NOT NULL,
    -- Markdown.
    body text NOT NULL,
    -- Empty text when there is none.
    blessing text NOT NULL,
    prayer_points text[] NOT NULL CHECK (array_position(prayer_points, NULL) IS NULL),
    -- A list such as [{"book": "Genesis", "chapter": 13}].
    readings jsonb NOT NULL CHECK (jsonb_typeof(readings) = 'array'),
    -- clock_timestamp() is the time of the write itself. now() would be the time the
    -- transaction began, which can be before a phone's last sync.
    updated_at timestamptz NOT NULL DEFAULT clock_timestamp(),
    created_at timestamptz NOT NULL DEFAULT clock_timestamp()
);

-- For "what changed since": undated rows are never sent, so they are left out.
-- Sorting by date already has an index, from UNIQUE.
CREATE INDEX devotionals_dated_updated_at ON devotionals (updated_at) WHERE date IS NOT NULL;

-- Moves updated_at only when something a phone receives has changed. Writing the same
-- content again leaves it alone, so phones don't download everything after each import.
CREATE FUNCTION devotionals_set_updated_at() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
    IF (NEW.date, NEW.title, NEW.series, NEW.author,
        NEW.key_verse_reference, NEW.key_verse_translation, NEW.key_verse_text,
        NEW.body, NEW.blessing, NEW.prayer_points, NEW.readings)
       IS DISTINCT FROM
       (OLD.date, OLD.title, OLD.series, OLD.author,
        OLD.key_verse_reference, OLD.key_verse_translation, OLD.key_verse_text,
        OLD.body, OLD.blessing, OLD.prayer_points, OLD.readings)
    THEN
        NEW.updated_at := clock_timestamp();
    ELSE
        NEW.updated_at := OLD.updated_at;
    END IF;
    RETURN NEW;
END;
$$;

CREATE TRIGGER devotionals_set_updated_at BEFORE UPDATE ON devotionals
    FOR EACH ROW EXECUTE FUNCTION devotionals_set_updated_at();
