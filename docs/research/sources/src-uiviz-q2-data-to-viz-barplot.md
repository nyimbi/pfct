# Barplot (Data to Viz chart catalogue page)

- locator-scope: archived extract for src-uiviz-q2-data-to-viz-barplot
- url: https://www.data-to-viz.com/graph/barplot.html
- fetched: 2026-12-12
- tier: T3 | kind: review | credibility: 0.6
- sha256: 1d4658352cef71b22cc4bf2491e7117fa35e0957b86e47cee80139e1d2e4cc4a
- raw: docs/research/sources/raw/src-uiviz-q2-data-to-viz-barplot.html | markdown: docs/research/sources/md/src-uiviz-q2-data-to-viz-barplot.md

## Passage 1
- locator: "What for"

> Here is an example showing the quantity of weapons exported by the top 20 largest exporters in 2017 (more info here): ## Show codeHide code ``` # Libraries library(tidyverse) library(hrbrthemes) library(kableExtra) options(knitr.table.format = "html") # Load dataset from github data <- read.table("https://raw.githubusercontent.com/holtzy/data_to_viz/master/Example_dataset/7_OneCatOneNum.csv", header=TRUE, sep=",") # Barplot data %>% filter(!is.na(Value)) %>% arrange(Value) %>% tail(20) %>% mutate(Country=factor(Country, Country)) %>% ggplot( aes(x=Country, y=Value) ) + geom_bar(stat="identity", fill="#69b3a2") + coord_flip() + theme_ipsum() + theme( panel.grid.minor.y = element_blank(), panel.grid.major.y = element_blank(), legend.position="none" ) + xlab("") + ylab("Weapon quantity (SIPRI trend-indicator value)") ``` ## What for A barplot shows the relationship between a numeric and a categoric variable. In the previous graphic, each country is a level of the categoric variable, and the quantity of weapon sold is the numeric variable. An `ordered` barplot is a very good choice here since it displays both the ranking of countries and their specific value. A barplot can also display values for `several levels of grouping` . In the following graphic, the number of given baby name is provided by name (level1) and per year (level2). With this kind of information it is possible to build a `grouped barplot` : ## Show codeHide code ``` # Libraries library(tidyverse) library(hrbrthemes) library(babynames) library(viridis) # Load dataset from github data <- babynames %>% filter(name %in% c("Ashley", "Amanda", "Jessica", "Patricia", "Linda", "Deborah", "Dorothy", "Betty", "Helen")) %>% filter(sex=="F") # A grouped barplot data %>% filter(name %in% c("Ashley", "Patricia", "Betty", "Helen")) %>% filter(year %in% c(1920, 1960, 2000)) %>% mutate(year=as.factor(year)) %>% ggplot( aes(x=year, y=n, fill=name)) + geom_bar(stat="identity", position="dodge") + scale_fill_viridis(discrete=TRUE, name="") + theme_ipsum() + ylab("Number of baby") ``` Instead of puting the bars one beside each other it is possible to stack them, resulting in a stacked barplot: ## Show codeHide code ``` # A grouped barplot data %>% filter(name %in% c("Ashley", "Patricia", "Betty", "Helen")) %>% filter(year %in% c(1920, 1960, 2000)) %>% mutate(year=as.factor(year)) %>% ggplot( aes(x=year, y=n, fill=name)) + geom_bar(stat="identity", width = 0.5) + scale_fill_viridis(discrete=TRUE, name="") + theme_ipsum() + ylab("Number of baby") ``` ## Variation Barplot is sometimes described as a boring way to visualize information, despite its incredible efficiency.

## Passage 2
- locator: "Common mistakes"

> If x is numeric, there is some space between the first bar geom_bar(stat="identity", fill=alpha("#69b3a2", 0.8)) + ylim(-7000,13000) + theme_minimal() + theme( axis.text = element_blank(), axis.title = element_blank(), panel.grid = element_blank(), plot.margin = unit(rep(-1,4), "cm") ) + coord_polar(start = 0) + geom_text(data=label_tmp, aes(x=id, y=Value+200, label=Country ), color="black", fontface="bold",alpha=0.6, size=2.5, angle= label_tmp$angle, hjust=label_tmp$hjust, inherit.aes = FALSE ) + geom_text( aes(x=24, y=8000, label="Who sells more weapons?"), color="black", inherit.aes = FALSE, data = data.frame()) ``` ## Common mistakes Do not confound barchart with histogram. A histogram has only a numeric variable as input and shows its distribution. Order your bars. If the levels of your categoric variable have no obvious order, order the bars following their values. Several values per group? Don’t use a barplot. Even with error bars, it hides information and other type of graphic like boxplot or violin are much more appropriate. ## Related ## Build your own The R, Python, React and D3 graph galleries are 4 websites providing hundreds of chart example, always providing the reproducible code.

## Claim

An ordered barplot shows both ranking and exact value; confusing a bar chart with a histogram, or using bars for several values per group, are named common mistakes.

## Stop

A tutorial catalogue page, not a study; it asserts practice rather than measuring reader accuracy.

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output); quotes are verbatim from that conversion, whitespace collapsed.
