# R quickstart: load AI Layoffs Register (keyless, CC BY 4.0) and US WARN Ticker History (Data Pass)
# Docs & self-serve Data Pass ($99/mo or $249/mo 5-Seat Team): https://ailayoffs.org/pricing#pro-plans

register_url <- "https://ailayoffs.org/api/register.csv"
register <- read.csv(register_url, stringsAsFactors = FALSE)
cat("Loaded AI Layoffs Register rows:", nrow(register), "\n")
print(head(register[, c("Company", "Date", "Sector", "Attribution", "Evidence.tier")], 5))

api_key <- Sys.getenv("AILAYOFFS_API_KEY")
if (nzchar(api_key)) {
  warn_url <- paste0("https://ailayoffs.org/api/licensed/warn-notices-by-ticker.csv?key=", utils::URLencode(api_key))
  warn_ticker <- read.csv(warn_url, stringsAsFactors = FALSE)
  cat("Loaded 2019+ ticker-keyed WARN rows:", nrow(warn_ticker), "\n")
} else {
  cat("Set AILAYOFFS_API_KEY to pull full 2019+ ticker-keyed and 2025+ all-employer US WARN CSVs.\n")
}
