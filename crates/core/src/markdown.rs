//! Splits a Markdown body into simple blocks, so both apps draw it the same way.

use pulldown_cmark::{Event, Parser, Tag, TagEnd};

use crate::model::{Block, BlockKind, Span};

pub fn blocks(markdown: &str) -> Vec<Block> {
    let mut out: Vec<Block> = Vec::new();
    let mut spans: Vec<Span> = Vec::new();
    // One entry per open list: Some(next number) for 1. 2. 3., None for bullets.
    let mut lists: Vec<Option<u64>> = Vec::new();
    let mut kind = BlockKind::Paragraph;
    let (mut bold, mut italic, mut quote) = (0u32, 0u32, 0u32);

    for event in Parser::new(markdown) {
        match event {
            Event::Start(Tag::List(first)) => {
                // Text of the outer item comes before a nested list.
                flush(&mut out, &mut spans, kind);
                lists.push(first);
            }
            Event::End(TagEnd::List(_)) => {
                lists.pop();
            }
            Event::Start(Tag::Item) => {
                kind = match lists.last_mut() {
                    Some(Some(next)) => {
                        let number = u32::try_from(*next).unwrap_or(u32::MAX);
                        *next += 1;
                        BlockKind::Numbered { number }
                    }
                    _ => BlockKind::Bullet,
                };
            }
            Event::End(TagEnd::Item) => {
                flush(&mut out, &mut spans, kind);
                kind = BlockKind::Paragraph;
            }
            Event::Start(Tag::Heading { .. }) => kind = BlockKind::Heading,
            Event::Start(Tag::BlockQuote(_)) => quote += 1,
            Event::End(TagEnd::BlockQuote(_)) => quote -= 1,
            Event::End(TagEnd::Paragraph) => {
                let this = match kind {
                    BlockKind::Paragraph if quote > 0 => BlockKind::Quote,
                    other => other,
                };
                flush(&mut out, &mut spans, this);
                // A second paragraph inside one list item is not a new item.
                kind = BlockKind::Paragraph;
            }
            Event::End(TagEnd::Heading(_)) => {
                flush(&mut out, &mut spans, kind);
                kind = BlockKind::Paragraph;
            }
            Event::Start(Tag::Strong) => bold += 1,
            Event::End(TagEnd::Strong) => bold -= 1,
            Event::Start(Tag::Emphasis) => italic += 1,
            Event::End(TagEnd::Emphasis) => italic -= 1,
            Event::Text(t) | Event::Code(t) | Event::Html(t) | Event::InlineHtml(t) => {
                push(&mut spans, &t, bold > 0, italic > 0);
            }
            Event::SoftBreak => push(&mut spans, " ", bold > 0, italic > 0),
            Event::HardBreak => push(&mut spans, "\n", bold > 0, italic > 0),
            _ => {}
        }
    }
    flush(&mut out, &mut spans, kind);
    out
}

/// Adds text, joining it to the last span when the style is the same.
fn push(spans: &mut Vec<Span>, text: &str, bold: bool, italic: bool) {
    match spans.last_mut() {
        Some(last) if last.bold == bold && last.italic == italic => last.text.push_str(text),
        _ => spans.push(Span {
            text: text.to_string(),
            bold,
            italic,
        }),
    }
}

fn flush(out: &mut Vec<Block>, spans: &mut Vec<Span>, kind: BlockKind) {
    if !spans.is_empty() {
        out.push(Block {
            kind,
            // `take` hands over the spans and leaves an empty list behind.
            spans: std::mem::take(spans),
        });
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    fn plain(block: &Block) -> String {
        block.spans.iter().map(|s| s.text.as_str()).collect()
    }

    #[test]
    fn keeps_bold_numbers_and_paragraphs() {
        let b = blocks("Hello *there*.\n\n1. **Fear.** Let go.\n2. Pride\n\n**Amen!**");
        assert_eq!(b.len(), 4);
        assert_eq!(b[0].kind, BlockKind::Paragraph);
        assert!(b[0].spans[1].italic);
        assert_eq!(b[1].kind, BlockKind::Numbered { number: 1 });
        assert!(b[1].spans[0].bold);
        assert_eq!(plain(&b[1]), "Fear. Let go.");
        assert_eq!(b[2].kind, BlockKind::Numbered { number: 2 });
        assert_eq!(b[3].kind, BlockKind::Paragraph);
        assert!(b[3].spans[0].bold);
    }

    #[test]
    fn numbers_continue_in_loose_lists() {
        let b = blocks("1. One\n\n   More on one.\n\n2. Two\n\n- dot\n\n> Quoted\n\n# Head");
        let kinds: Vec<_> = b.iter().map(|x| x.kind).collect();
        assert_eq!(
            kinds,
            [
                BlockKind::Numbered { number: 1 },
                BlockKind::Paragraph,
                BlockKind::Numbered { number: 2 },
                BlockKind::Bullet,
                BlockKind::Quote,
                BlockKind::Heading,
            ]
        );
    }
}
