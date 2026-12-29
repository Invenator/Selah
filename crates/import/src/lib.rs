//! Checks the `.md` devotionals, loads them into Postgres, prints them as JSON for the
//! apps' backup set, and compares them with the Pastor's originals.

pub mod backup;
pub mod files;
pub mod load;
pub mod original;
pub mod words;
