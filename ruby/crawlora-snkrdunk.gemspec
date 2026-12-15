require_relative "lib/crawlora/snkrdunk/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-snkrdunk"
  spec.version = Crawlora::Snkrdunk::VERSION
  spec.summary = "SNKRDUNK API client for Crawlora (14 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted SNKRDUNK API. Access sneakers and trading cards, active and used listings, pricing charts, and sales history. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=snkrdunk-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-snkrdunk", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-snkrdunk/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
