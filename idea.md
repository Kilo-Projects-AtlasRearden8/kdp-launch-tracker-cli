Problem: KDP authors launching a book have dozens of small tasks across pre-launch, launch week, and post-launch (set price, upload file, publish paperback/ebook, set up Amazon Ads, request reviews, track royalties) and no single local tool to track which tasks are done per book, how much ad spend each book costs, how many reviews each book has, and royalty totals per book. Example: Dylan published "The Massive AI Manual" and needs to track that the ebook is live, the paperback is pending, $47 was spent on Amazon Ads this month, 12 reviews are collected, and $210 in royalties earned—all without sharing book data with any online service.

Who: Self-published authors and small presses publishing on Amazon KDP, especially beginner authors publishing one or a few books who need a simple local tracker.

Today: They cope with spreadsheets, paper notebooks, or memory, which is error-prone: ad spend is forgotten, review counts go stale, royalty totals are guessed, and launch tasks get missed because nothing reminds them per book.

Alternatives: (1) Amazon KDP dashboard—shows royalties and sales but not per-book launch task checklists or ad spend combined with royalties, and requires internet/login. (2) Generic spreadsheets—flexible but no structure, no validation, no CSV export of a normalized book/task model, and no tests.

Why this wins: A tiny Python CLI with local JSON storage stores per-book launch tasks, ad spend, reviews, and royalties offline with no keys or accounts, exports CSV for the author's records, includes tested math (royalty calculations, ad spend totals, review deltas), and stays beginner-friendly with plain-English commands.

VERDICT: BUILD
