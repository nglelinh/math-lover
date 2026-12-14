# frozen_string_literal: true

# Sidebar chapter rows, computed ONCE per build.
#
# _includes/sidebar.html used to rebuild the whole chapter menu (every lesson of the language,
# ~125 KB of HTML) by scanning site.pages / site.posts for every one of the ~2,500 pages, which is
# O(N^2). Most pages (Toán Tuổi Thơ issues and articles, home, tools...) are outside every chapter,
# so they all get exactly the same chapter rows. This generator runs after every other generator
# (priority :lowest) and publishes in site.data:
#
#   sidebar_chapters_html[lang]   _includes/sidebar-chapters.html rendered for a page with no chapter
#                                 and a URL that is not in the menu
#   sidebar_menu_urls[lang]       "|url|url|...|" of every chapter page and lesson of that language
#                                 (pages whose URL is in the menu render the rows themselves)
#
# The rows are rendered with the same include, so the output is identical to the inline rendering.
# sidebar.html falls back to rendering the include when the cache is missing.

module Jekyll
  class SiteIndexes < Generator
    safe true
    priority :lowest

    def generate(site)
      langs = Array(site.config["languages"]).map(&:to_s)
      langs |= site.pages.map { |p| p.data["lang"] }.compact.map(&:to_s)
      langs |= site.posts.docs.map { |d| d.data["lang"] }.compact.map(&:to_s)
      langs.uniq!

      html = {}
      urls = {}
      template = Liquid::Template.parse("{% include sidebar-chapters.html %}")
      langs.each do |lang|
        menu = site.pages.select { |p| p.data["lang"].to_s == lang }.map(&:url)
        menu += site.posts.docs.select { |d| d.data["lang"].to_s == lang }.map(&:url)
        urls[lang] = "|" + menu.uniq.join("|") + "|"
        payload = site.site_payload
        payload["page"] = { "url" => "", "lang" => lang }
        payload["current_lang"] = lang
        html[lang] = template.render!(payload, :registers => { :site => site, :page => payload["page"] })
      end
      site.data["sidebar_menu_urls"] = urls
      site.data["sidebar_chapters_html"] = html
    end
  end
end
