# Live HTTP Probe Report — All 141 `truth_source` Descriptors

- **Checked at:** `2026-12-20T05:17:29Z` (initial pass `2026-12-20T04:16:51Z`
- **Total descriptors:** `141` (`public_repo/truth_sources/*.yaml`)
- **HTTP 200 OK:** **`141 / 141` (100.0%)**
- **404 / 410 (dead endpoints):** **`0`**
- **Status distribution:** `{"200": 141}`

Notes:
- Zero API keys or private tokens were used for any probe.
- Parameterized endpoints (e.g., CoinGecko, NVD, Google/AdGuard DoH, Open-Meteo, TradingView, CertSpotter) were probed with valid example query parameters defined in each descriptor.
- `vessel_digitraffic_ais.yaml` requires gzip (`Accept-Encoding: gzip`) + `Digitraffic-User` header per Digitraffic API policy.
- `stock_yahoo_chart.yaml`, `stock_yahoo_query2.yaml`, and `weather_met_no.yaml` require a standard `User-Agent` header.
- Any non-200 transient upstream response (e.g., `502` on `cert.europa.eu`) is disclosed honestly as observed during this run.

| File | Slug | HTTP | Latency (s) | Intents | Probe |
|---|---|---:|---:|---|---|
| `acad_openalex_work.yaml` | `truth-openalex-works-api` | **200** | 0.50 | `ACADEMIC_SEARCH_GENERAL` | plain GET |
| `ara_circle_stablecoins.yaml` | `truth-circle-stablecoins-supply` | **200** | 0.34 | `ASSET_RESERVE_ATTESTATION_GENERAL` | plain GET |
| `ara_tether_transparency.yaml` | `truth-tether-transparency-reserves` | **200** | 0.41 | `ASSET_RESERVE_ATTESTATION_GENERAL` | plain GET |
| `b2b_gleif_lei.yaml` | `truth-gleif-lei-registry` | **200** | 0.29 | `B2B_IDENTITY_ENRICHMENT_GENERAL` | plain GET |
| `code_github_commit.yaml` | `truth-github-commit-patch-api` | **200** | 0.45 | `CODE_PATCH_VERIFY_GENERAL` | plain GET |
| `crypto_binance.yaml` | `truth-binance-spot-price` | **200** | 0.69 | `CRYPTO_PRICE_USD` | plain GET |
| `crypto_binance_us.yaml` | `truth-binance-us-spot-price` | **200** | 1.10 | `CRYPTO_PRICE_USD` | plain GET |
| `crypto_bitfinex.yaml` | `truth-bitfinex-pub-ticker` | **200** | 0.24 | `CRYPTO_PRICE_USD` | plain GET |
| `crypto_bitget.yaml` | `truth-bitget-spot-tickers-v2` | **200** | 0.91 | `CRYPTO_PRICE_USD` | plain GET |
| `crypto_bitstamp.yaml` | `truth-bitstamp-ticker` | **200** | 0.66 | `CRYPTO_PRICE_USD` | plain GET |
| `crypto_blockchain_info.yaml` | `truth-blockchain-info-ticker` | **200** | 0.25 | `CRYPTO_PRICE_USD` | plain GET |
| `crypto_bybit.yaml` | `truth-bybit-spot-ticker` | **200** | 0.45 | `CRYPTO_PRICE_USD` | plain GET |
| `crypto_coinbase.yaml` | `truth-coinbase-spot-v2` | **200** | 0.21 | `CRYPTO_PRICE_USD` | plain GET |
| `crypto_coinbase_exchange.yaml` | `truth-coinbase-exchange-ticker` | **200** | 0.20 | `CRYPTO_PRICE_USD` | plain GET |
| `crypto_coingecko.yaml` | `truth-coingecko-simple-price` | **200** | 0.21 | `CRYPTO_PRICE_USD` | parameterized |
| `crypto_coinlore.yaml` | `truth-coinlore-ticker-api` | **200** | 0.24 | `CRYPTO_PRICE_USD` | plain GET |
| `crypto_coinpaprika.yaml` | `truth-coinpaprika-ticker` | **200** | 0.21 | `CRYPTO_PRICE_USD` | plain GET |
| `crypto_gateio.yaml` | `truth-gateio-spot-tickers` | **200** | 2.38 | `CRYPTO_PRICE_USD` | plain GET |
| `crypto_gemini.yaml` | `truth-gemini-pubticker` | **200** | 0.64 | `CRYPTO_PRICE_USD` | plain GET |
| `crypto_kraken.yaml` | `truth-kraken-public-ticker` | **200** | 0.32 | `CRYPTO_PRICE_USD` | plain GET |
| `crypto_kucoin.yaml` | `truth-kucoin-level1-ticker` | **200** | 0.43 | `CRYPTO_PRICE_USD` | parameterized |
| `crypto_mexc.yaml` | `truth-mexc-ticker-price` | **200** | 0.23 | `CRYPTO_PRICE_USD` | plain GET |
| `cve_circl_5.yaml` | `truth-circl-cve-5-1` | **200** | 0.25 | `CVE_LOOKUP_CVSS` | plain GET |
| `cve_cisa_kev.yaml` | `truth-cisa-kev-catalog` | **200** | 0.48 | `CVE_LOOKUP_CVSS` | plain GET |
| `cve_enisa_euvd.yaml` | `truth-enisa-euvd-api` | **200** | 0.26 | `CVE_LOOKUP_CVSS` | plain GET |
| `cve_first_epss.yaml` | `truth-first-epss` | **200** | 0.22 | `CVE_LOOKUP_CVSS` | plain GET |
| `cve_github_advisories.yaml` | `truth-github-advisories-rest` | **200** | 0.86 | `CVE_LOOKUP_CVSS` | plain GET |
| `cve_mitre_cveawg.yaml` | `truth-mitre-cveawg-v5` | **200** | 0.72 | `CVE_LOOKUP_CVSS` | plain GET |
| `cve_msrc_cvrf_v3.yaml` | `truth-msrc-cvrf-v3` | **200** | 1.09 | `CVE_LOOKUP_CVSS` | plain GET |
| `cve_nist_nvd.yaml` | `truth-nvd-cve-2-0` | **200** | 1.87 | `CVE_LOOKUP_CVSS` | parameterized |
| `cve_osv_dev.yaml` | `truth-osv-dev-vulns` | **200** | 0.41 | `CVE_LOOKUP_CVSS` | plain GET |
| `cve_redhat_securitydata.yaml` | `truth-redhat-securitydata-cve` | **200** | 0.64 | `CVE_LOOKUP_CVSS` | plain GET |
| `cve_ubuntu_security.yaml` | `truth-ubuntu-security-cve` | **200** | 0.42 | `CVE_LOOKUP_CVSS` | retry |
| `email_google_doh_dmarc.yaml` | `truth-google-doh-dmarc-txt` | **200** | 0.20 | `EMAIL_SECURITY_GENERAL` | parameterized |
| `eq_seekingalpha_realtime.yaml` | `truth-seekingalpha-realtime-quotes` | **200** | 0.65 | `STOCK_PRICE_US_EQUITY` | plain GET |
| `eq_webull_realtime.yaml` | `truth-webull-realtime-quote` | **200** | 0.35 | `STOCK_PRICE_US_EQUITY` | plain GET |
| `event_usgs_earthquakes.yaml` | `truth-usgs-earthquake-geojson` | **200** | 0.21 | `EVENT_OUTCOME_RESOLUTION_GENERAL` | plain GET |
| `fact_wikidata_entity.yaml` | `truth-wikidata-entitydata-json` | **200** | 1.29 | `FACT_CHECK_GENERAL` | plain GET |
| `fin_treasury_debt_to_penny.yaml` | `truth-us-treasury-debt-to-penny` | **200** | 0.52 | `FINANCIAL_DATA_GENERAL` | plain GET |
| `fin_worldbank_gdp.yaml` | `truth-worldbank-gdp-indicator` | **200** | 0.38 | `FINANCIAL_DATA_GENERAL` | plain GET |
| `fx_cnb_daily_fixing.yaml` | `truth-cnb-daily-fx-fixing` | **200** | 0.24 | `FX_NOW_EUR`, `FX_NOW_CAD`, `FX_NOW_SEK`, `CURRENCY_EXCHANGE_CONVERT` | plain GET |
| `fx_coinbase_v2_rates.yaml` | `truth-coinbase-exchange-rates` | **200** | 0.42 | `FX_NOW_EUR`, `FX_NOW_CAD`, `FX_NOW_SEK`, `CURRENCY_EXCHANGE_CONVERT` | plain GET |
| `fx_ecb_sdw.yaml` | `truth-ecb-sdw-exr` | **200** | 2.81 | `FX_NOW_EUR`, `FX_NOW_CAD`, `FX_NOW_SEK` | plain GET |
| `fx_floatrates.yaml` | `truth-floatrates-usd` | **200** | 0.69 | `FX_NOW_EUR`, `FX_NOW_CAD`, `FX_NOW_SEK`, `CURRENCY_EXCHANGE_CONVERT` | plain GET |
| `fx_frankfurter_dev.yaml` | `truth-frankfurter-dev-v1` | **200** | 0.21 | `FX_NOW_EUR`, `FX_NOW_CAD`, `FX_NOW_SEK`, `CURRENCY_EXCHANGE_CONVERT` | plain GET |
| `fx_nationalbanken_xml.yaml` | `truth-nationalbanken-fx-xml` | **200** | 0.24 | `FX_NOW_EUR`, `FX_NOW_CAD`, `FX_NOW_SEK`, `CURRENCY_EXCHANGE_CONVERT` | plain GET |
| `fx_nbp_table_a.yaml` | `truth-nbp-table-a-fx` | **200** | 0.27 | `FX_NOW_EUR`, `FX_NOW_CAD`, `FX_NOW_SEK`, `CURRENCY_EXCHANGE_CONVERT` | plain GET |
| `fx_norges_bank_sdmx.yaml` | `truth-norges-bank-exr` | **200** | 0.53 | `FX_NOW_EUR`, `FX_NOW_CAD`, `FX_NOW_SEK`, `CURRENCY_EXCHANGE_CONVERT` | plain GET |
| `fx_now_bank_of_canada.yaml` | `truth-bank-of-canada-valet` | **200** | 0.39 | `FX_NOW_CAD` | plain GET |
| `fx_open_er_api.yaml` | `truth-open-er-api-usd` | **200** | 0.22 | `FX_NOW_EUR`, `FX_NOW_CAD`, `FX_NOW_SEK`, `CURRENCY_EXCHANGE_CONVERT` | plain GET |
| `fx_rba_f11_csv.yaml` | `truth-rba-f11-exchange-rates` | **200** | 1.19 | `FX_NOW_EUR`, `FX_NOW_CAD`, `FX_NOW_SEK`, `CURRENCY_EXCHANGE_CONVERT` | plain GET |
| `fx_riksbank_swea.yaml` | `truth-sveriges-riksbank-swea` | **200** | 0.41 | `FX_NOW_SEK`, `CURRENCY_EXCHANGE_CONVERT` | plain GET |
| `fx_us_treasury_fiscaldata.yaml` | `truth-us-treasury-fx-rates` | **200** | 0.50 | `FX_NOW_EUR`, `FX_NOW_CAD`, `FX_NOW_SEK`, `CURRENCY_EXCHANGE_CONVERT` | plain GET |
| `game_lichess_tv_channels.yaml` | `truth-lichess-tv-channels` | **200** | 0.25 | `GAME_RESULT_GENERAL` | plain GET |
| `game_opendota_promatches.yaml` | `truth-opendota-pro-matches` | **200** | 0.33 | `GAME_RESULT_GENERAL` | plain GET |
| `health_githubstatus.yaml` | `truth-github-statuspage-api` | **200** | 0.21 | `API_HEALTH_CHECK_GENERAL` | plain GET |
| `ip_geo_geojs.yaml` | `truth-geojs-ip-geolocation` | **200** | 0.21 | `IP_GEOLOCATION_GENERAL` | plain GET |
| `ip_geo_ipquery.yaml` | `truth-ipquery-geolocation` | **200** | 0.47 | `IP_GEOLOCATION_GENERAL` | plain GET |
| `ip_geo_ipwhois.yaml` | `truth-ipwho-is-geolocation` | **200** | 0.21 | `IP_GEOLOCATION_GENERAL` | plain GET |
| `malware_circl_hashlookup.yaml` | `truth-circl-hashlookup-sha256` | **200** | 0.23 | `MALWARE_DETECTION_HASH` | plain GET |
| `malware_circl_hashlookup_md5.yaml` | `truth-circl-hashlookup-md5` | **200** | 0.23 | `MALWARE_DETECTION_HASH` | plain GET |
| `malware_circl_hashlookup_sha1.yaml` | `truth-circl-hashlookup-sha1` | **200** | 0.38 | `MALWARE_DETECTION_HASH` | plain GET |
| `malware_cymru_mhr_md5.yaml` | `truth-team-cymru-mhr-md5-doh` | **200** | 0.29 | `MALWARE_DETECTION_HASH` | parameterized |
| `malware_cymru_mhr_sha1.yaml` | `truth-team-cymru-mhr-sha1-doh` | **200** | 0.30 | `MALWARE_DETECTION_HASH` | parameterized |
| `malware_filescan_reputation.yaml` | `truth-filescan-io-hash-reputation` | **200** | 12.77 | `MALWARE_DETECTION_HASH` | parameterized |
| `mining_braiins_difficulty.yaml` | `truth-braiins-difficulty-stats` | **200** | 0.82 | `MINING_HASHPRICE_VERIFY_GENERAL` | plain GET |
| `mining_braiins_hashrate.yaml` | `truth-braiins-hashrate-stats` | **200** | 0.53 | `MINING_HASHPRICE_VERIFY_GENERAL` | plain GET |
| `mining_mempool_difficulty.yaml` | `truth-mempool-difficulty-adjustment` | **200** | 0.21 | `MINING_HASHPRICE_VERIFY_GENERAL` | plain GET |
| `mw_adguard_mhr_md5.yaml` | `truth-team-cymru-mhr-md5-adguard` | **200** | 0.52 | `MALWARE_DETECTION_HASH` | plain GET |
| `mw_adguard_mhr_sha1.yaml` | `truth-team-cymru-mhr-sha1-adguard` | **200** | 0.52 | `MALWARE_DETECTION_HASH` | plain GET |
| `mw_alienvault_otx_file.yaml` | `truth-alienvault-otx-file-hash` | **200** | 1.01 | `MALWARE_DETECTION_HASH` | retry |
| `pay_openiban_validate.yaml` | `truth-openiban-mod97-validator` | **200** | 0.32 | `PAYMENT_METHOD_VERIFY_GENERAL` | plain GET |
| `port_shodan_internetdb.yaml` | `truth-shodan-internetdb-ports` | **200** | 0.22 | `PORT_SCAN_AUDIT_GENERAL` | plain GET |
| `sanctions_goplus_address.yaml` | `truth-goplus-address-sanctions` | **200** | 0.41 | `SANCTIONS_SCREENING_MATCH_GENERAL` | plain GET |
| `sanctions_network_list.yaml` | `truth-sanctions-network-postgrest` | **200** | 1.09 | `SANCTIONS_SCREENING_MATCH_GENERAL` | plain GET |
| `ship_faa_nasstatus.yaml` | `truth-faa-nasstatus-delays` | **200** | 0.20 | `SHIPMENT_DELAY_RISK_GENERAL` | plain GET |
| `sku_steam_appdetails.yaml` | `truth-steam-store-appdetails` | **200** | 0.37 | `SKU_IN_STOCK_GENERAL` | parameterized |
| `sports_espn_nba.yaml` | `truth-espn-nba-scoreboard` | **200** | 0.23 | `SPORTS_SCORE_GENERAL` | plain GET |
| `ssl_adguard_doh_caa.yaml` | `truth-adguard-doh-caa` | **200** | 0.18 | `SSL_VERIFICATION_CERT` | parameterized |
| `ssl_alidns_doh_caa.yaml` | `truth-alidns-doh-caa` | **200** | 0.36 | `SSL_VERIFICATION_CERT` | plain GET |
| `ssl_alidns_doh_tlsa.yaml` | `truth-alidns-doh-tlsa` | **200** | 0.36 | `SSL_VERIFICATION_CERT` | plain GET |
| `ssl_certspotter.yaml` | `truth-sslmate-certspotter-ct` | **200** | 0.44 | `SSL_VERIFICATION_CERT` | parameterized |
| `ssl_google_doh_caa.yaml` | `truth-google-doh-caa` | **200** | 0.19 | `SSL_VERIFICATION_CERT` | parameterized |
| `ssl_google_doh_tlsa.yaml` | `truth-google-doh-tlsa` | **200** | 0.20 | `SSL_VERIFICATION_CERT` | plain GET |
| `ssl_labs_cache.yaml` | `truth-qualys-ssllabs-v3` | **200** | 0.95 | `SSL_VERIFICATION_CERT` | parameterized |
| `ssl_networkcalc_cert.yaml` | `truth-networkcalc-tls-cert` | **200** | 0.59 | `SSL_VERIFICATION_CERT` | plain GET |
| `stock_robinhood_quotes.yaml` | `truth-robinhood-public-quotes` | **200** | 0.37 | `STOCK_PRICE_US_EQUITY` | plain GET |
| `stock_tradingview_symbol.yaml` | `truth-tradingview-symbol-quote` | **200** | 0.31 | `STOCK_PRICE_US_EQUITY` | parameterized |
| `stock_yahoo_chart.yaml` | `truth-yahoo-finance-chart` | **200** | 0.34 | `STOCK_PRICE_US_EQUITY` | parameterized+hdr |
| `stock_yahoo_query2.yaml` | `truth-yahoo-finance-chart-q2` | **200** | 0.36 | `STOCK_PRICE_US_EQUITY` | parameterized+hdr |
| `stock_zacks_quote_feed.yaml` | `truth-zacks-quote-feed` | **200** | 1.38 | `STOCK_PRICE_US_EQUITY` | plain GET |
| `threat_blocklist_de.yaml` | `truth-blocklist-de-all-ips` | **200** | 0.27 | `THREAT_INTELLIGENCE_INDICATOR` | plain GET |
| `threat_cert_eu_rss.yaml` | `truth-cert-eu-advisories-rss` | **200** | 0.38 | `THREAT_INTELLIGENCE_INDICATOR` | retry (recovered from transient 502) |
| `threat_cinsscore_badguys.yaml` | `truth-cinsscore-ci-badguys` | **200** | 1.81 | `THREAT_INTELLIGENCE_INDICATOR` | plain GET |
| `threat_cisa_advisories_rss.yaml` | `truth-cisa-advisories-rss` | **200** | 2.10 | `THREAT_INTELLIGENCE_INDICATOR` | plain GET |
| `threat_cisa_kev.yaml` | `truth-cisa-kev-threat-intel` | **200** | 1.44 | `THREAT_INTELLIGENCE_INDICATOR` | plain GET |
| `threat_emergingthreats_ips.yaml` | `truth-emergingthreats-compromised-ips` | **200** | 0.67 | `THREAT_INTELLIGENCE_INDICATOR` | plain GET |
| `threat_feodo_blocklist.yaml` | `truth-abusech-feodo-ipblocklist` | **200** | 0.39 | `THREAT_INTELLIGENCE_INDICATOR` | plain GET |
| `threat_feodo_full.yaml` | `truth-abusech-feodo-full-history` | **200** | 1.25 | `THREAT_INTELLIGENCE_INDICATOR` | plain GET |
| `threat_greensnow_blocklist.yaml` | `truth-greensnow-ip-blocklist` | **200** | 1.30 | `THREAT_INTELLIGENCE_INDICATOR` | plain GET |
| `threat_ip_sans_dshield.yaml` | `truth-sans-isc-ip-reputation` | **200** | 0.53 | `THREAT_IP_REPUTATION_GENERAL` | plain GET |
| `threat_malpedia_family.yaml` | `truth-fraunhofer-malpedia-family` | **200** | 0.34 | `THREAT_INTELLIGENCE_INDICATOR` | plain GET |
| `threat_otx_ipv4.yaml` | `truth-alienvault-otx-ipv4` | **200** | 0.37 | `THREAT_INTELLIGENCE_INDICATOR` | plain GET |
| `threat_ransomware_live.yaml` | `truth-ransomware-live-v2` | **200** | 0.53 | `THREAT_INTELLIGENCE_INDICATOR` | plain GET |
| `threat_sans_isc_ip.yaml` | `truth-sans-isc-dshield-ip` | **200** | 0.82 | `THREAT_INTELLIGENCE_INDICATOR` | plain GET |
| `threat_shodan_internetdb.yaml` | `truth-shodan-internetdb` | **200** | 0.19 | `THREAT_INTELLIGENCE_INDICATOR` | plain GET |
| `threat_spamhaus_drop_v4.yaml` | `truth-spamhaus-drop-v4` | **200** | 0.44 | `THREAT_INTELLIGENCE_INDICATOR` | plain GET |
| `threat_stopforumspam_ip.yaml` | `truth-stopforumspam-ip-api` | **200** | 0.37 | `THREAT_INTELLIGENCE_INDICATOR` | parameterized |
| `token_goplus_holders.yaml` | `truth-goplus-token-holder-count` | **200** | 0.40 | `TOKEN_HOLDER_COUNT_GENERAL` | plain GET |
| `token_honeypot_holders.yaml` | `truth-honeypot-is-token-holders` | **200** | 0.25 | `TOKEN_HOLDER_COUNT_GENERAL` | parameterized |
| `tx_blockchain_rawtx.yaml` | `truth-blockchain-info-rawtx` | **200** | 0.24 | `CRYPTO_TRANSFER_VERIFY_GENERAL` | plain GET |
| `uptime_cloudflarestatus.yaml` | `truth-cloudflare-statuspage-uptime` | **200** | 0.25 | `SERVER_UPTIME_MONITOR_GENERAL` | plain GET |
| `url_alienvault_otx_domain.yaml` | `truth-alienvault-otx-domain` | **200** | 2.54 | `URL_SCAN_VERDICT` | plain GET |
| `url_alienvault_otx_url.yaml` | `truth-alienvault-otx-url` | **200** | 0.92 | `URL_SCAN_VERDICT` | plain GET |
| `url_google_safebrowsing.yaml` | `truth-google-safebrowsing-status` | **200** | 0.78 | `URL_SCAN_VERDICT` | plain GET |
| `url_openphish_feed.yaml` | `truth-openphish-community-feed` | **200** | 0.21 | `URL_SCAN_VERDICT` | plain GET |
| `url_phish_report_hosting.yaml` | `truth-phish-report-hosting` | **200** | 0.38 | `URL_SCAN_VERDICT` | parameterized |
| `url_phishstats_feed.yaml` | `truth-phishstats-phishing-api` | **200** | 0.33 | `URL_SCAN_VERDICT` | plain GET |
| `url_pulsedive_indicator.yaml` | `truth-pulsedive-domain-risk` | **200** | 0.56 | `URL_SCAN_VERDICT` | parameterized |
| `url_sinking_yachts.yaml` | `truth-phish-sinking-yachts` | **200** | 0.72 | `URL_SCAN_VERDICT` | plain GET |
| `urlscan_search.yaml` | `truth-urlscan-search-v1` | **200** | 2.15 | `URL_SCAN_VERDICT` | plain GET |
| `vessel_digitraffic_ais.yaml` | `truth-digitraffic-finland-ais` | **200** | 0.33 | `VESSEL_TELEMETRY_VERIFY_GENERAL` | gzip+hdr |
| `vuln_first_epss_triage.yaml` | `truth-first-epss-triage` | **200** | 0.20 | `VULNERABILITY_TRIAGE_GENERAL` | plain GET |
| `vuln_osv_dev_triage.yaml` | `truth-osv-dev-advisory-triage` | **200** | 0.37 | `VULNERABILITY_TRIAGE_GENERAL` | plain GET |
| `weather_7timer_civil.yaml` | `truth-7timer-civil-weather` | **200** | 0.31 | `WEATHER_CHECK_TEMPERATURE` | plain GET |
| `weather_aviationweather_metar.yaml` | `truth-aviationweather-metar` | **200** | 0.33 | `WEATHER_CHECK_TEMPERATURE` | parameterized |
| `weather_bom_australia.yaml` | `truth-australia-bom-observations` | **200** | 0.64 | `WEATHER_CHECK_TEMPERATURE` | plain GET |
| `weather_brightsky.yaml` | `truth-brightsky-dwd` | **200** | 0.23 | `WEATHER_CHECK_TEMPERATURE` | parameterized |
| `weather_hko_rhrread.yaml` | `truth-hong-kong-observatory-rhrread` | **200** | 7.54 | `WEATHER_CHECK_TEMPERATURE` | plain GET |
| `weather_met_no.yaml` | `truth-met-norway-forecast` | **200** | 0.26 | `WEATHER_CHECK_TEMPERATURE` | parameterized+hdr |
| `weather_nws_station.yaml` | `truth-nws-observations` | **200** | 0.29 | `WEATHER_CHECK_TEMPERATURE` | plain GET |
| `weather_openmeteo.yaml` | `truth-open-meteo-current` | **200** | 0.26 | `WEATHER_CHECK_TEMPERATURE` | parameterized |
| `weather_sg_air_temp.yaml` | `truth-singapore-nea-air-temperature` | **200** | 0.40 | `WEATHER_CHECK_TEMPERATURE` | plain GET |
| `weather_smhi_metobs.yaml` | `truth-smhi-metobs-temp` | **200** | 0.28 | `WEATHER_CHECK_TEMPERATURE` | plain GET |
| `weather_wttr.yaml` | `truth-wttr-in-json` | **200** | 0.22 | `WEATHER_CHECK_TEMPERATURE` | plain GET |
| `wx_eccc_canada_realtime.yaml` | `truth-eccc-citypage-realtime` | **200** | 0.57 | `WEATHER_CHECK_TEMPERATURE` | plain GET |
| `wx_forecast_openmeteo.yaml` | `truth-open-meteo-hourly-forecast` | **200** | 0.25 | `WEATHER_FORECAST_GENERAL` | parameterized |
| `wx_jma_japan_overview.yaml` | `truth-jma-forecast-overview` | **200** | 0.45 | `WEATHER_CHECK_TEMPERATURE` | plain GET |
| `xchain_mempool_tip.yaml` | `truth-mempool-btc-tip-height` | **200** | 0.21 | `CROSS_CHAIN_STATE_VERIFY_GENERAL` | plain GET |
| `yield_frax_sfrxeth_summary.yaml` | `truth-frax-frxeth-yield-summary` | **200** | 1.43 | `CRYPTO_YIELD_RATE_GENERAL` | plain GET |
| `yield_lido_steth_apr.yaml` | `truth-lido-steth-apr` | **200** | 0.33 | `CRYPTO_YIELD_RATE_GENERAL` | plain GET |


## Wave TS11–TS13 Extension (2026-12-20T06:03:38Z)

All **37 / 37 (100.0%)** newly added no-key HTTPS `truth_source` descriptors (9 TS11 + 15 TS12 + 13 TS13) returned **live HTTP 200 OK** with `Go-http-client/2.0` and passed local schema/SSRF validation (`178 / 178` total valid YAMLs across `68` unique canonical intents).

| File | Intent | Endpoint |
|---|---|---|
| `audit_goplus_token_sec.yaml` | `SMART_CONTRACT_AUDIT_GENERAL` | `https://api.gopluslabs.io/api/v1/token_security/1?contract_addresses=0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48` |
| `codegen_pypi_metadata.yaml` | `CODE_GENERATION_GENERAL` | `https://pypi.org/pypi/requests/json` |
| `coderev_deps_dev.yaml` | `CODE_REVIEW_GENERAL` | `https://api.deps.dev/v3/systems/pypi/packages/requests/versions/2.32.3` |
| `docauth_crossref_doi.yaml` | `DOCUMENT_AUTHENTICITY_GENERAL` | `https://api.crossref.org/works/10.1038/nature12373` |
| `imgver_nasa_images.yaml` | `IMAGE_VERIFICATION_GENERAL` | `https://images-api.nasa.gov/search?nasa_id=PIA12235` |
| `lang_dictionary_api.yaml` | `LANGUAGE_TRANSLATION_GENERAL` | `https://api.dictionaryapi.dev/api/v2/entries/en/hello` |
| `loan_nyfed_sofr.yaml` | `LOAN_INTEREST_RATE_QUOTE_GENERAL` | `https://markets.newyorkfed.org/api/rates/secured/sofr/last/5.json` |
| `mal_botvrij_sha256.yaml` | `MALWARE_DETECTION_HASH` | `https://www.botvrij.eu/data/ioclist.sha256.raw` |
| `mal_malshare_daily_sha256.yaml` | `MALWARE_DETECTION_HASH` | `https://malshare.com/daily/malshare.current.sha256.txt` |
| `mediauth_nasa_epic_enhanced.yaml` | `MEDIA_AUTHENTICITY_CHECK_GENERAL` | `https://epic.gsfc.nasa.gov/api/enhanced` |
| `news_hn_algolia_search.yaml` | `NEWS_SEARCH_GENERAL` | `https://hn.algolia.com/api/v1/search?tags=front_page&hitsPerPage=5` |
| `news_hn_topstories.yaml` | `NEWS_HEADLINES_GENERAL` | `https://hacker-news.firebaseio.com/v0/topstories.json` |
| `prod_openfda_drug_label.yaml` | `PRODUCT_AUTHENTICITY_GENERAL` | `https://api.fda.gov/drug/label.json?limit=1` |
| `qa_stackexchange_top.yaml` | `QUESTION_ANSWERING_GENERAL` | `https://api.stackexchange.com/2.3/questions?order=desc&sort=votes&site=stackoverflow&pagesize=3` |
| `regver_github_ci_runs.yaml` | `REGRESSION_VERIFY_GENERAL` | `https://api.github.com/repos/python/cpython/actions/runs?per_page=3` |
| `research_crossref_works.yaml` | `RESEARCH_QUERY_GENERAL` | `https://api.crossref.org/works?query=machine+learning&rows=2` |
| `research_pubmed_esearch.yaml` | `RESEARCH_SYNTHESIS_GENERAL` | `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=crispr&retmode=json&retmax=3` |
| `route_binance_depth.yaml` | `OPTIMAL_EXECUTION_ROUTE_GENERAL` | `https://api.binance.com/api/v3/depth?symbol=BTCUSDT&limit=5` |
| `sat_nasa_epic.yaml` | `SATELLITE_IMAGERY_ANALYSIS_GENERAL` | `https://epic.gsfc.nasa.gov/api/natural` |
| `secrev_first_epss.yaml` | `SECURITY_REVIEW_GENERAL` | `https://api.first.org/data/v1/epss?cve=CVE-2024-3094` |
| `sensor_usgs_earthquakes.yaml` | `SENSOR_TELEMETRY_VERIFY_GENERAL` | `https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_hour.geojson` |
| `socbot_bluesky_profile.yaml` | `SOCIAL_BOT_DETECTION_GENERAL` | `https://public.api.bsky.app/xrpc/app.bsky.actor.getProfile?actor=bsky.app` |
| `ssl_dnssb_caa.yaml` | `SSL_VERIFICATION_CERT` | `https://doh.sb/dns-query?name=example.com&type=CAA` |
| `ssl_doh360_caa.yaml` | `SSL_VERIFICATION_CERT` | `https://doh.360.cn/resolve?name=example.com&type=257` |
| `ssl_google_ct_logs.yaml` | `SSL_VERIFICATION_CERT` | `https://www.gstatic.com/ct/log_list/v3/log_list.json` |
| `ssl_mozilla_tls_guidelines.yaml` | `SSL_VERIFICATION_CERT` | `https://ssl-config.mozilla.org/guidelines/latest.json` |
| `stock_cnbc_quote.yaml` | `STOCK_PRICE_US_EQUITY` | `https://quote.cnbc.com/quote-html-webservice/restQuote/symbolType/symbol?symbols=AAPL&requestMethod=itv&noform=1&partnerId=2&fund=1&exthrs=1&output=json` |
| `storm_nws_alerts.yaml` | `STORM_ALERT_GENERAL` | `https://api.weather.gov/alerts/active?status=actual&severity=Severe` |
| `taskq_openssf_scorecard.yaml` | `TASK_EXECUTION_QUALITY_GENERAL` | `https://api.securityscorecards.dev/projects/github.com/ossf/scorecard` |
| `telegraph_github_bounties.yaml` | `TELEGRAPH_KNOWLEDGE_GENERAL` | `https://api.github.com/repos/telegraphprotocol/bounties` |
| `txrisk_goplus_addr_sec.yaml` | `TRANSACTION_RISK_GENERAL` | `https://api.gopluslabs.io/api/v1/address_security/0x8589427373D6D84E98730D7795D8f6f8731FDA16?chain_id=1` |
| `url_botvrij_ioc.yaml` | `URL_SCAN_VERDICT` | `https://www.botvrij.eu/data/ioclist.url.raw` |
| `urlsafe_goplus_phishing.yaml` | `URL_SAFE_GENERAL` | `https://api.gopluslabs.io/api/v1/phishing_site?url=https://example.com` |
| `vendor_brreg_no.yaml` | `VENDOR_VERIFY_GENERAL` | `https://data.brreg.no/enhetsregisteret/api/enheter/923609016` |
| `vidver_nasa_video_search.yaml` | `VIDEO_VERIFICATION_GENERAL` | `https://images-api.nasa.gov/search?media_type=video&q=shuttle&page_size=2` |
| `wash_binance_trades.yaml` | `WASH_TRADING_DETECTION_GENERAL` | `https://api.binance.com/api/v3/trades?symbol=BTCUSDT&limit=5` |
| `websearch_stackexchange.yaml` | `WEB_SEARCH_GENERAL` | `https://api.stackexchange.com/2.3/search?intitle=python&site=stackoverflow&pagesize=3` |
