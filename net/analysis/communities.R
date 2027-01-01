# Citation network analysis: citation counts, Louvain communities, stability, agreement with language / study type.
# Input:  analysis/nodes.csv, analysis/edges.csv (written by export_for_r.py)
# Output: analysis/node_metrics.csv (per paper) and results.json (summary used by the web page)
# Run from the net/ folder:  Rscript analysis/communities.R
suppressMessages({library(igraph); library(jsonlite)})
invisible(suppressWarnings(Sys.setlocale("LC_CTYPE", "C.UTF-8")))  # paper labels contain non-ASCII letters
nodes <- read.csv("analysis/nodes.csv", fileEncoding = "UTF-8", stringsAsFactors = FALSE)
edges <- read.csv("analysis/edges.csv", fileEncoding = "UTF-8", stringsAsFactors = FALSE)
nodes$has_reference_list <- nodes$has_reference_list == 1
g <- graph_from_data_frame(edges, directed = TRUE, vertices = nodes)
yr <- setNames(nodes$year, nodes$id)

# citation counts; "potential citers" = later (or same-year) papers with a reference list, plus any actual citer
cited_by <- degree(g, mode = "in"); cites <- degree(g, mode = "out")
potential <- sapply(nodes$id, function(a) {
  later <- nodes$id[nodes$id != a & nodes$has_reference_list & nodes$year >= yr[a]]
  length(union(later, names(neighbors(g, a, mode = "in"))))
})
newer <- edges[yr[edges$cited] > yr[edges$citing], ]

# community detection: undirected graph without papers lacking a reference list and without isolates
to_undir <- if (exists("as_undirected")) as_undirected else as.undirected  # name differs between igraph versions
u <- to_undir(g, mode = "collapse")
u <- delete_vertices(u, nodes$id[!nodes$has_reference_list])
u <- delete_vertices(u, V(u)[degree(u) == 0])
ids <- sort(V(u)$name)
runs <- lapply(0:99, function(s) {
  set.seed(s); cl <- cluster_louvain(u, resolution = 1)
  m <- membership(cl)[ids]
  # relabel: largest community = 1; ties by alphabetically first member
  grp <- split(names(m), m)
  ord <- order(-lengths(grp), sapply(grp, min))
  lab <- setNames(integer(length(m)), names(m))
  for (i in seq_along(ord)) lab[grp[[ord[i]]]] <- i
  list(mod = modularity(cl), lab = lab)
})
mods <- sapply(runs, `[[`, "mod")
best <- runs[[which.max(mods)]]; com <- best$lab
# communities with fewer than MIN_SIZE papers are reported as "not assigned" (too small to interpret)
MIN_SIZE <- 3
small <- names(which(table(com) < MIN_SIZE))
unassigned <- names(com)[as.character(com) %in% small]
com <- com[!names(com) %in% unassigned]
com[] <- match(com, sort(unique(com)))  # renumber 1..k, order by size kept
ids <- names(com)
pairs <- combn(length(runs), 2)
stab <- apply(pairs, 2, function(p) compare(runs[[p[1]]]$lab, runs[[p[2]]]$lab, method = "adjusted.rand"))
lan <- nodes$language[match(ids, nodes$id)]; sty <- nodes$study_type[match(ids, nodes$id)]
f <- function(x) as.integer(factor(x))
agree <- function(x, m) round(compare(f(x), com, method = m), 3)
# categories of each paper (all categories its scales belong to)
catl <- setNames(strsplit(nodes$categories, "; ", fixed = TRUE), nodes$id)
# overlapping NMI (McDaid, Greene & Hurley, 2011, arXiv:1110.2515; after Lancichinetti, Fortunato & Kertesz, 2009):
# NMI for covers, in which a paper may belong to several categories; 0 = no relation, 1 = identical groupings
hh <- function(p) ifelse(p > 0, -p * log2(p), 0)
Hb <- function(x) { p <- mean(x); hh(p) + hh(1 - p) }
Hcond <- function(x, Y) {  # H(X_k | Y): best-matching set of Y; matches no better than chance are ignored
  best <- NA
  for (y in Y) {
    p11 <- mean(x & y); p10 <- mean(x & !y); p01 <- mean(!x & y); p00 <- mean(!x & !y)
    if (hh(p11) + hh(p00) > hh(p01) + hh(p10)) best <- min(best, hh(p11) + hh(p10) + hh(p01) + hh(p00) - Hb(y), na.rm = TRUE)
  }
  if (is.na(best)) Hb(x) else best
}
as_sets <- function(L) { labs <- sort(unique(unlist(L))); lapply(setNames(labs, labs), function(l) vapply(L, function(s) l %in% s, logical(1))) }
onmi <- function(XL, YL) {
  X <- as_sets(XL); Y <- as_sets(YL); HX <- sum(sapply(X, Hb)); HY <- sum(sapply(Y, Hb))
  0.5 * (HX - sum(sapply(X, Hcond, Y = Y)) + HY - sum(sapply(Y, Hcond, Y = X))) / max(HX, HY)
}
comL <- as.list(as.character(com)); catc <- unname(catl[ids])
onmi_cat <- onmi(catc, comL); onmi_sty <- onmi(as.list(sty), comL); onmi_lan <- onmi(as.list(lan), comL)
# chance level for categories: shuffle the papers' category sets 2,000 times
set.seed(2026)
null_onmi <- replicate(2000, onmi(sample(catc), comL))

# check for research groups: remove the links between papers that share an author (family name + first initial,
# from the reference metadata) and rerun the same community detection
auth <- setNames(strsplit(ifelse(is.na(nodes$authors), "", nodes$authors), "; ", fixed = TRUE), nodes$id)
auth <- lapply(auth, function(x) x[nzchar(x)])  # papers without author metadata share no author
shared <- mapply(function(a, b) length(intersect(auth[[a]], auth[[b]])) > 0, edges$citing, edges$cited)
u2 <- to_undir(graph_from_data_frame(edges[!shared, ], directed = TRUE, vertices = nodes), mode = "collapse")
u2 <- delete_vertices(u2, nodes$id[!nodes$has_reference_list])
u2 <- delete_vertices(u2, V(u2)[degree(u2) == 0])
ids2 <- sort(V(u2)$name)
runs2 <- lapply(0:99, function(s) { set.seed(s); cl <- cluster_louvain(u2, resolution = 1); list(mod = modularity(cl), lab = membership(cl)[ids2]) })
mods2 <- sapply(runs2, `[[`, "mod"); com2 <- runs2[[which.max(mods2)]]$lab
small2 <- names(which(table(com2) < MIN_SIZE)); com2 <- com2[!as.character(com2) %in% small2]
stab2 <- apply(pairs, 2, function(p) compare(runs2[[p[1]]]$lab, runs2[[p[2]]]$lab, method = "adjusted.rand"))
i2 <- names(com2); c2L <- as.list(as.character(com2)); catc2 <- unname(catl[i2])
onmi2_cat <- onmi(catc2, c2L); onmi2_sty <- onmi(as.list(nodes$study_type[match(i2, nodes$id)]), c2L); onmi2_lan <- onmi(as.list(nodes$language[match(i2, nodes$id)]), c2L)
set.seed(2026)
null2 <- replicate(2000, onmi(sample(catc2), c2L))

# composition of each community
comp <- list()
for (k in sort(unique(com))) {
  mem <- names(com)[com == k]
  co <- if (length(mem) > 1) apply(combn(mem, 2), 2, function(p) mean(sapply(runs, function(r) r$lab[p[1]] == r$lab[p[2]]))) else 1
  tab <- function(x, n = 99) { t <- sort(table(x), decreasing = TRUE); t <- head(t, n); lapply(names(t), function(nm) list(nm, as.integer(t[[nm]]))) }
  top <- head(mem[order(-cited_by[mem], mem)], 8)
  comp[[as.character(k)]] <- list(size = length(mem),
    categories = tab(unlist(catl[mem])), languages = tab(nodes$language[match(mem, nodes$id)], 6),
    top = lapply(top, function(v) list(v, unname(cited_by[v]))), mean_coassign = round(mean(co), 3), min_coassign = round(min(co), 3),
    together_all = sum(sapply(runs, function(r) length(unique(r$lab[mem])) == 1)), study = tab(nodes$study_type[match(mem, nodes$id)]))
}
mix <- function(a, b) { t <- table(paste0(a, b)); setNames(as.list(as.integer(t)), names(t)) }
st <- nodes$study_type; names(st) <- nodes$id
topc <- head(nodes$id[order(-cited_by, nodes$id)], 12)
res <- list(
  n_nodes_graph = vcount(g), n_edges = ecount(g), n_edges_graph = ecount(g), n_nodes_community = vcount(u), n_edges_community = ecount(u),
  modularity_best = round(max(mods), 3), modularity_range = round(range(mods), 3), n_communities = length(unique(com)),
  stability_mean_ARI = round(mean(stab), 3), stability_min_ARI = round(min(stab), 3),
  ARI_vs_language = agree(lan, "adjusted.rand"), NMI_vs_language = agree(lan, "nmi"),
  ARI_vs_study = agree(sty, "adjusted.rand"), NMI_vs_study = agree(sty, "nmi"),
  oNMI_vs_categories = round(onmi_cat, 3), oNMI_vs_study = round(onmi_sty, 3), oNMI_vs_language = round(onmi_lan, 3),
  oNMI_categories_null_mean = round(mean(null_onmi), 3), oNMI_categories_null_p99 = round(quantile(null_onmi, 0.99)[[1]], 3), oNMI_categories_null_max = round(max(null_onmi), 3),
  newer_cited_edges = nrow(newer), newer_examples = lapply(seq_len(min(8, nrow(newer))), function(i) c(newer$citing[i], newer$cited[i])),
  shared_author_links = sum(shared), noshared_edges = sum(!shared), noshared_n_nodes = vcount(u2), noshared_n_communities = length(unique(com2)),
  noshared_n_unassigned = length(ids2) - length(i2), noshared_modularity = round(max(mods2), 3),
  noshared_stability_mean_ARI = round(mean(stab2), 3), noshared_stability_min_ARI = round(min(stab2), 3),
  noshared_oNMI_vs_categories = round(onmi2_cat, 3), noshared_oNMI_vs_study = round(onmi2_sty, 3), noshared_oNMI_vs_language = round(onmi2_lan, 3),
  noshared_oNMI_null_p99 = round(quantile(null2, 0.99)[[1]], 3),
  min_community_size = MIN_SIZE, unassigned = unassigned, n_unassigned = length(unassigned),
  isolates = setdiff(nodes$id[nodes$has_reference_list], V(u)$name), hollow = nodes$id[!nodes$has_reference_list],
  communities = comp, top_cited = lapply(topc, function(v) list(v, unname(cited_by[v]), unname(potential[v]))),
  edges_shared_category = round(mean(mapply(function(a, b) length(intersect(catl[[a]], catl[[b]])) > 0, edges$citing, edges$cited)), 3),
  studytype_mixing = { t <- sort(table(paste(st[edges$citing], "->", st[edges$cited])), decreasing = TRUE); setNames(as.list(as.integer(t)), names(t)) },
  software = paste0(R.version.string, "; igraph ", packageVersion("igraph"), "; jsonlite ", packageVersion("jsonlite")))
write_json(res, "results.json", auto_unbox = TRUE, pretty = TRUE, digits = NA)
write.csv(data.frame(id = nodes$id, cited_by = unname(cited_by[nodes$id]), cites = unname(cites[nodes$id]), potential_citers = unname(potential[nodes$id]),
                     community = unname(com[nodes$id])), "analysis/node_metrics.csv", row.names = FALSE, na = "", fileEncoding = "UTF-8")
cat("R analysis done:", vcount(u), "papers in", length(unique(com)), "communities; modularity", round(max(mods), 3),
    "\n")
