#let db = json("../cv-data.json")
#let person = db.profile
#let records = db.entries
#let selected(view) = db.views.at(view).map(id => records.at(id))
#let group(prefix) = records.pairs().filter(p => p.first().starts-with("academic." + prefix + ".")).map(p => p.last())
#set document(title: person.name + " — Academic Curriculum Vitae", author: person.name)
#set text(font: "Libertinus Serif", size: 10.5pt, lang: "en")
#set par(leading: 3pt, spacing: 4pt)
#set page(paper: "a4", margin: (x: 18mm, top: 16mm, bottom: 18mm), footer: context [
  #line(length: 100%, stroke: 0.4pt + luma(160))
  #set text(size: 9pt)
  #link(person.links.scholar)[Google Scholar]  ·  #link(person.links.github)[GitHub]  ·  #link(person.links.publications)[Publications]
  #h(1fr)#counter(page).display()
])
#let section(title, rows) = {
  if rows.len() == 0 { return }
  v(7pt)
  grid(
    columns: (33mm, 1fr), column-gutter: 5mm, row-gutter: 4.6pt,
    ..rows.enumerate().map(((i, item)) => (
      if i == 0 { text(font: "Libertinus Sans", weight: "bold", size: 10pt, title) },
      block(breakable: false, item),
    )).flatten()
  )
}
#let dated(title, dates) = grid(columns: (1fr, auto), column-gutter: 8pt, title, dates)
#let paper(p, prefix: []) = [
  #let title = strong(p.title)
  #prefix#if "url" in p { link(p.url, title) } else { title }\
  #text(size: 9.8pt, p.citation)
]
#let quantity(x) = str(if calc.fract(x) == 0 { int(x) } else { x })
#let allocation(p) = if "hours" in p { quantity(p.hours) + " hours" } else if "nights" in p { quantity(p.nights) + " nights" } else { p.allocation_note }

#grid(columns: (1fr, auto), align: (left, right),
  [#text(size: 26pt, weight: "bold", person.name)\
   #smallcaps(records.at(person.current_position).title)],
  [#person.academic_location\
   #link("mailto:" + person.email, person.email)\
   #link(person.links.homepage, person.links.homepage.replace("https://",""))])
#line(length: 100%, stroke: 0.6pt)

#section("Education", group("education").map(p => [
  #dated(strong(p.degree + " in " + p.field + ", " + p.institution), p.dates)
  #emph("Advisor: " + p.advisor)
]))
#section("Awards & Honors", selected("awards").map(p => dated([*#p.title* · #p.institution], p.dates)))
#section("First-Author Publications & Manuscripts", selected("publications").map(p => paper(p)))
#section("Selected Co-author Publications", selected("selected_coauthor").map(p => paper(p)))
#section("Research & Academic Positions", group("research_positions").map(p => dated([*#p.title* · #p.institution], p.dates)))
#section("Talks & Posters", selected("presentations").map(p => dated([#p.type · *#p.event* — #p.topic], p.date)))
#pagebreak(weak: true)
#section("Mentorship & Teaching", selected("teaching").map(p => [
  #dated([*#p.title* · #p.teaching.institution_abbreviation], p.teaching.at("dates", default: p.dates))
  #p.teaching.description
]))
#section("Professional Service", selected("service").map(p => dated([*#p.role* — #p.description], p.dates)))
#let private-time = json(bytes(sys.inputs.at("private-time", default: "[]")))
#section("Awarded Telescope Time", (private-time + selected("telescope_time")).map(p => [
  #dated(strong(p.facility), p.semester_or_years)
  #p.role · #allocation(p) · #if "program_type" in p { p.program_type + " · " }#p.program_id#if "purpose" in p { " · " + p.purpose }
]))
#section("Telescope Observing", selected("observing").map(p => dated([*#p.role* — #p.description], p.dates)))
#if "inquiries" in sys.inputs {
  let inquiries = json(bytes(sys.inputs.inquiries))
  section("Media Inquiries", inquiries.map(p => [
    #dated(strong(p.outlet), p.date)
    #p.description
  ]))
}
#section("Media Coverage", selected("media_coverage").map(p => [
  #dated([*#link(p.url, p.outlet)* — “#p.title”#if p.at("interview", default: false) [ · Interview with #p.author]], str(p.year))
]))
#section("Skills", selected("skills").map(p => [*#p.category*: #p.description]))
#pagebreak(weak: true)
#section("Publication List", selected("publication_list").enumerate().map(((i, p)) => paper(p, prefix: [#(i+1). ])))
