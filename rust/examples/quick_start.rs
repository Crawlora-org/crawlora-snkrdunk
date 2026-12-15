use crawlora_snkrdunk::{Client, ModelSnkrdunkSearchResponseDoc, SnkrdunkSearchParams};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .snkrdunk
        .search(SnkrdunkSearchParams {
            q: Some("Nike".to_owned()),
            per_page: Some(3),
            ..Default::default()
        })
        .await?;
    let data: ModelSnkrdunkSearchResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
