//! Reads the text of the Pastor's originals in `content/devotionals/raw`.

use std::error::Error;
use std::fs;
use std::io::{Cursor, Read};
use std::path::Path;

use quick_xml::events::Event;
use quick_xml::reader::Reader;

/// The words of a `.txt`, `.md` or `.docx`, one paragraph per line.
pub fn read(path: &Path) -> Result<String, Box<dyn Error>> {
    let bytes = fs::read(path)?;
    match path.extension().and_then(|e| e.to_str()) {
        Some("txt" | "md") => Ok(String::from_utf8(bytes)?),
        Some("docx") => {
            // A Word document is a zip file, and its text is in this part.
            let mut document = String::new();
            zip::ZipArchive::new(Cursor::new(bytes))?
                .by_name("word/document.xml")?
                .read_to_string(&mut document)?;
            word_text(&document)
        }
        _ => Err("is not a .txt, .md or .docx file".into()),
    }
}

/// Word puts text in `w:t`, inside paragraphs, `w:p`. Text deleted with "track changes" is
/// in `w:delText`, so it is left out.
fn word_text(xml: &str) -> Result<String, Box<dyn Error>> {
    let mut reader = Reader::from_str(xml);
    let mut text = String::new();
    let mut in_text = false;
    loop {
        match reader.read_event()? {
            Event::Start(tag) if tag.name().as_ref() == "w:t" => in_text = true,
            Event::End(tag) if tag.name().as_ref() == "w:t" => in_text = false,
            Event::End(tag) if tag.name().as_ref() == "w:p" => text.push('\n'),
            Event::Empty(tag) => match tag.name().as_ref() {
                "w:br" | "w:cr" => text.push('\n'),
                "w:tab" => text.push(' '),
                "w:noBreakHyphen" => text.push('-'),
                _ => {}
            },
            Event::Text(part) if in_text => text.push_str(&part.xml10_content()),
            // Such as &amp; or &#8217;
            Event::GeneralRef(part) if in_text => match part.resolve_char_ref()? {
                Some(letter) => text.push(letter),
                None => text.push_str(
                    quick_xml::escape::resolve_predefined_entity(&part)
                        .ok_or("has a character that can't be read")?,
                ),
            },
            Event::Eof => return Ok(text),
            _ => {}
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn reads_the_text_of_a_word_document() {
        let xml = "<w:document><w:p><w:r><w:t>Ruth &amp; Bo</w:t></w:r><w:r><w:t>az&#8217;s\
            </w:t><w:br/><w:t>field</w:t><w:delText>gone</w:delText></w:r></w:p>\
            <w:p><w:r><w:t>Next</w:t></w:r></w:p></w:document>";
        assert_eq!(word_text(xml).unwrap(), "Ruth & Boaz’s\nfield\nNext\n");
    }
}
