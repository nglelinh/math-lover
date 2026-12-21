# frozen_string_literal: true

# Sidebar chapter rows and chapter-post lookup, computed ONCE per build.
module Jekyll
  class SiteIndexes < Generator
    safe true
    priority :lowest

    def generate(site)
      langs = Array(site.config["languages"]).map(&:to_s)
      langs |= site.pages.map { |p| p.data["lang"] }.compact.map(&:to_s)
      langs |= site.posts.docs.map { |d| d.data["lang"] }.compact.map(&:to_s)
      langs.uniq!

      # Precompute chapter_pages_by_lang and chapter_posts_by_lang_chapter once (O(N))
      chapter_pages_by_lang = {}
      chapter_posts_by_lang_chapter = {}
      langs.each do |lang|
        in_lang_pages = site.pages.select { |p| p.data["lang"].to_s == lang && p.data["layout"] == "page" }
        sequenced = in_lang_pages.select { |p| !p.data["sequence"].nil? }.sort_by { |p| p.data["sequence"].to_i }
        unsequenced = in_lang_pages.select { |p| p.data["sequence"].nil? }.sort_by { |p| p.data["chapter"].to_s }
        chapter_pages_by_lang[lang] = sequenced + unsequenced

        in_lang_posts = site.posts.docs.select { |d| d.data["lang"].to_s == lang }
        groups = {}
        in_lang_posts.each do |post|
          ch = post.data["chapter"]
          next if ch.nil?
          key = ch.to_s
          (groups[key] ||= []) << post
          # Also index by normalized integer string ("04" and "4") if numeric
          if key =~ /\A\d+\z/
            nkey = key.to_i.to_s
            (groups[nkey] ||= []) << post if nkey != key
          end
        end
        groups.each do |k, list|
          list.uniq!
          vis = list.reject { |p| p.data["hidden"] == true }.sort_by { |p| [p.data["order"].to_i, p.data["title"].to_s] }
          arc = list.select { |p| p.data["hidden"] == true }.sort_by { |p| [p.data["order"].to_i, p.data["title"].to_s] }
          groups[k] = vis + arc
        end
        chapter_posts_by_lang_chapter[lang] = groups
      end

      site.data["chapter_pages_by_lang"] = chapter_pages_by_lang
      site.data["chapter_posts_by_lang_chapter"] = chapter_posts_by_lang_chapter

      html = {}
      urls = {}
      template = Liquid::Template.parse("{% include sidebar-chapters.html %}")
      langs.each do |lang|
        menu = site.pages.select { |p| p.data["lang"].to_s == lang && p.data["layout"] == "page" && !p.data["chapter"].nil? }.map(&:url)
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
