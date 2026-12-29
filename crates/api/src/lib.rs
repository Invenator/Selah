//! The server that sends devotionals to phones. So far it holds only the database table.

/// Every file in `crates/api/migrations`, built into the program.
mod embedded {
    refinery::embed_migrations!("migrations");
}

/// Applies the migrations this database doesn't have yet. Safe to run again.
/// Returns how many it applied.
pub async fn migrate(db: &mut tokio_postgres::Client) -> Result<usize, refinery::Error> {
    let report = embedded::migrations::runner().run_async(db).await?;
    Ok(report.applied_migrations().len())
}
