"""Portfolio en ligne de Bineta Diouf."""
import base64
import hmac
import json
import uuid
from html import escape
from pathlib import Path

import streamlit as st

BASE = Path(__file__).parent
DATA = BASE / "data.json"
CV_PDF = BASE / "cv.pdf"
NAVY, NAVY_INK = "#193141", "#eef4f7"

st.set_page_config(page_title="Bineta Diouf · Portfolio", layout="wide")

st.markdown(f"""
<style>
.block-container {{ max-width: 1000px; padding-top: 2rem; }}
:root {{ --primary-color: #F97316; }}
.stApp h1, .stApp h2, .stApp h3 {{ color: #C2410C; }}
.stButton button, .stDownloadButton button, .stLinkButton a {{
    border-color: #F97316 !important; border-radius: 8px !important;
}}
.stButton button[kind="primary"], .stDownloadButton button[kind="primary"] {{
    background-color: #F97316 !important; color: white !important;
}}
.stTabs [data-baseweb="tab"][aria-selected="true"] {{ color: #EA580C !important; }}
.stTabs [data-baseweb="tab-highlight"] {{ background-color: #F97316 !important; }}
.stApp a {{ color: #EA580C !important; }}
[data-testid="stVerticalBlockBorderWrapper"] {{ border-color: #FED7AA !important; }}

.project-card {{
    background: linear-gradient(145deg, #fff, #fff7ed);
    border: 1px solid #fed7aa; border-radius: 16px; padding: 22px;
    min-height: 225px; margin-bottom: 12px;
    box-shadow: 0 4px 14px rgba(0,0,0,.04);
    transition: all .25s ease;
}}
.project-card:hover {{
    transform: translateY(-4px);
    box-shadow: 0 10px 24px rgba(249,115,22,.12);
    border-color: #F97316;
}}
.project-number {{ color: #F97316; font-size: 12px; font-weight: 800; letter-spacing: 2px; }}
.project-icon {{ font-size: 28px; margin: 12px 0; }}
.project-title {{ font-size: 18px; font-weight: 750; line-height: 1.3; color: #193141; margin-bottom: 8px; }}
.project-context {{ color: #64748b; font-size: 13px; min-height: 34px; margin-bottom: 12px; }}
.project-date {{ display: inline-block; background: #ffedd5; color: #c2410c; padding: 5px 10px; border-radius: 20px; font-size: 12px; font-weight: 650; }}

.about-panel {{
    background: linear-gradient(135deg, #193141 0%, #294b5d 100%);
    color: #f8fafc; border-radius: 18px; padding: 28px 30px;
    margin: 8px 0 22px; box-shadow: 0 8px 24px rgba(25,49,65,.14);
}}
.about-kicker {{ color: #fdba74; font-size: 11px; font-weight: 800; letter-spacing: 2px; text-transform: uppercase; }}
.about-text {{ color: #f8fafc; font-size: 16px; line-height: 1.75; margin-top: 12px; }}
.section-label {{ color: #c2410c; font-size: 12px; font-weight: 800; letter-spacing: 1.5px; margin: 18px 0 10px; text-transform: uppercase; }}
.info-chip {{ display: inline-block; background: #fff7ed; border: 1px solid #fed7aa; color: #9a3412;
    padding: 8px 12px; border-radius: 10px; margin: 4px 5px 4px 0; font-size: 13px; font-weight: 650; }}
.experience-card {{
    background: linear-gradient(145deg, #ffffff, #f8fafc);
    border: 1px solid #dbe5ec; border-left: 5px solid #F97316;
    border-radius: 15px; padding: 21px; min-height: 190px; margin-bottom: 12px;
    box-shadow: 0 4px 14px rgba(25,49,65,.05); transition: all .22s ease;
}}
.experience-card:hover {{ transform: translateY(-3px); border-color: #fdba74; box-shadow: 0 9px 22px rgba(25,49,65,.10); }}
.experience-number {{ color: #ea580c; font-size: 11px; font-weight: 800; letter-spacing: 1.7px; }}
.experience-role {{ color: #193141; font-size: 18px; font-weight: 750; line-height: 1.3; margin: 10px 0 6px; }}
.experience-org {{ color: #475569; font-size: 14px; font-weight: 600; }}
.experience-meta {{ color: #64748b; font-size: 12px; margin-top: 12px; }}

.cv {{ display: grid; grid-template-columns: 1fr 2fr; border: 1px solid #d8e0e5;
       border-radius: 4px; overflow: hidden; box-shadow: 0 8px 30px rgba(0,0,0,.10); }}
.cv aside {{ background: {NAVY}; color: {NAVY_INK}; padding: 26px 20px; }}
.cv main {{ background: #fff; color: #1c2b35; padding: 26px 24px; }}
.cv h1 {{ font-size: 26px; line-height: 1.1; margin: 0 0 8px; color: {NAVY_INK}; }}
.cv .tag {{ font-size: 15px; opacity: .9; margin-bottom: 18px; }}
.cv h4 {{ margin: 20px 0 6px; font-size: 12px; letter-spacing: .1em; text-transform: uppercase; }}
.cv aside h4 {{ border-bottom: 1px solid rgba(255,255,255,.25); padding-bottom: 4px; color: {NAVY_INK}; }}
.cv main h4 {{ border-bottom: 2px solid {NAVY}; padding-bottom: 4px; color: #1c2b35; }}
.cv .it {{ font-size: 13px; margin-bottom: 12px; overflow-wrap: anywhere; }}
.cv .m {{ font-size: 12px; opacity: .75; }}
.cv ul {{ margin: 4px 0 0; padding-left: 16px; }}
.cv p, .cv div {{ font-size: 13px; }}

/* En-tête : contacts à gauche, identité et photo à droite */
.profile-layout {{
    display: grid; grid-template-columns: 210px minmax(0, 1fr);
    gap: 26px; align-items: center; margin-bottom: 25px;
}}
.header-contact {{
    background: #fff7ed; border: 1px solid #fed7aa; border-radius: 14px;
    padding: 16px; display: flex; flex-direction: column; gap: 9px;
}}
.header-contact-title {{
    color: #9a3412; font-size: 11px; font-weight: 800;
    letter-spacing: 1.5px; text-transform: uppercase; margin-bottom: 3px;
}}
.header-contact a {{
    color: #c2410c !important; font-size: 13px; font-weight: 650;
    text-decoration: none; overflow-wrap: anywhere;
}}
.header-contact a:hover {{ text-decoration: underline; }}
.header-contact-phone {{ color: #475569; font-size: 13px; overflow-wrap: anywhere; }}
.profile-header {{ display: flex; align-items: center; gap: 25px; min-width: 0; }}
.profile-photo {{ width: 150px; height: 150px; object-fit: cover; border-radius: 50%; border: 4px solid #F97316; }}
.profile-info {{ flex: 1; min-width: 0; }}
@media (max-width: 700px) {{
    .cv {{ grid-template-columns: 1fr; }}
    .profile-layout {{ grid-template-columns: 1fr; gap: 16px; }}
    .header-contact {{ order: 2; }}
}}
@media (max-width: 600px) {{
    .profile-header {{ flex-direction: column; text-align: center; }}
}}
</style>
""", unsafe_allow_html=True)


def load():
    return json.loads(DATA.read_text(encoding="utf-8"))


if "d" not in st.session_state:
    st.session_state.d = load()
d = st.session_state.d


def e(value):
    return escape(str(value or ""))


def url(value):
    value = (value or "").strip()
    if not value:
        return ""
    return value if value.startswith(("http://", "https://")) else "https://" + value


def dates(item):
    return " – ".join(v for v in (item.get("start"), item.get("end")) if v)


def meta_line(item, *extra):
    return " · ".join(v for v in (dates(item), item.get("place"), *extra) if v)


def header(data):
    profile, public = data["profile"], data.get("public", {})
    mime_types = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png", ".webp": "image/webp"}
    photo = next((f for f in sorted(BASE.iterdir()) if f.is_file()
                  and f.stem.lower() == "photo" and f.suffix.lower() in mime_types), None)
    photo_html = ""
    if photo:
        encoded = base64.b64encode(photo.read_bytes()).decode()
        photo_html = f'<img src="data:{mime_types[photo.suffix.lower()]};base64,{encoded}" class="profile-photo" alt="Photo">'

    links = []
    for key, label in (("linkedin", "LinkedIn"), ("github", "GitHub"), ("website", "Site web")):
        if profile.get(key):
            links.append((label, url(profile[key])))
    if public.get("show_email") and profile.get("email"):
        links.append(("E-mail", "mailto:" + profile["email"]))

    contact_items = "".join(
        f'<a href="{e(href)}" target="_blank" rel="noopener noreferrer">{e(label)}</a>'
        for label, href in links
    )
    phone_html = (
        f'<div class="header-contact-phone">Téléphone : {e(profile["phone"])}</div>'
        if public.get("show_phone") and profile.get("phone") else ""
    )
    contact_html = (
        '<div class="header-contact"><div class="header-contact-title">Me contacter</div>'
        + (contact_items or '<span class="header-contact-phone">Coordonnées non renseignées</span>')
        + phone_html + '</div>'
    )

    identity_html = (
        '<div class="profile-header">' + photo_html + '<div class="profile-info">'
        + f'<h1>{e(profile.get("name"))}</h1><p><b>{e(profile.get("headline"))}</b></p>'
        + '</div></div>'
    )
    st.markdown(
        '<div class="profile-layout">' + contact_html + identity_html + '</div>',
        unsafe_allow_html=True
    )
    info = " · ".join(v for v in (profile.get("city"), profile.get("availability")) if v)
    if info:
        st.caption(info)


def page_about(data):
    profile = data.get("profile", {})
    summary = profile.get("summary", "")
    st.markdown(
        '<div class="about-panel"><div class="about-kicker">À propos de moi</div>'
        + (f'<div class="about-text">{e(summary)}</div>' if summary else
           '<div class="about-text">Étudiante ingénieure en science de la donnée, intéressée par la data, les statistiques et leurs applications.</div>')
        + '</div>', unsafe_allow_html=True)

    education = data.get("education", [])
    if education:
        item = education[0]
        st.markdown('<div class="section-label">Mon parcours actuel</div>', unsafe_allow_html=True)
        st.markdown(
            '<div class="experience-card"><div class="experience-number">FORMATION</div>'
            + f'<div class="experience-role">{e(item.get("degree", ""))}</div>'
            + f'<div class="experience-org">{e(item.get("school", ""))}</div>'
            + f'<div class="experience-meta">{e(meta_line(item))}</div></div>',
            unsafe_allow_html=True)

    domains = data.get("search_domains", [])
    if domains:
        st.markdown('<div class="section-label">Domaines d’intérêt</div>', unsafe_allow_html=True)
        st.markdown("".join(f'<span class="info-chip">{e(domain)}</span>' for domain in domains),
                    unsafe_allow_html=True)


def page_experiences(data):
    experiences = data.get("experiences", [])
    if not experiences:
        st.info("Aucune expérience pour l'instant.")
        return
    st.markdown("Découvrez mes expériences professionnelles et les compétences développées sur le terrain.")
    columns = st.columns(2)
    for index, item in enumerate(experiences):
        role = item.get("role", "Expérience")
        org = item.get("org", "")
        with columns[index % 2]:
            st.markdown(
                f'<div class="experience-card"><div class="experience-number">EXPÉRIENCE {index + 1:02d}</div>'
                + f'<div class="experience-role">{e(role)}</div>'
                + f'<div class="experience-org">{e(org)}</div>'
                + f'<div class="experience-meta">{e(meta_line(item, item.get("kind", "")))}</div></div>',
                unsafe_allow_html=True)
            with st.expander("Voir les missions"):
                for bullet in item.get("bullets", []):
                    st.markdown(f"- {bullet}")


def page_projects(data):
    projects = data.get("projects", [])
    if not projects:
        st.info("Aucun projet pour l'instant.")
        return
    st.markdown("Découvrez les projets réalisés dans le cadre de ma formation et de mes expériences collectives.")
    icon_rules = [
        (("train", "tourisme"), "🚆"),
        (("ingénieuses", "ingenieuses"), "👩‍🔬"),
        (("urgence", "climatique"), "🌍"),
        (("statistique", "analyse"), "📊"),
        (("enquête", "enquete"), "🔎"),
        (("régression", "regression"), "📈"),
        (("sncf",), "🚄"),
    ]
    columns = st.columns(2)
    for index, item in enumerate(projects):
        title = item.get("title", "Projet sans titre")
        normalized_title = title.lower()
        icon = next((symbol for words, symbol in icon_rules if any(word in normalized_title for word in words)), "💡")
        context = e(item.get("context", ""))
        date = e(dates(item) or "Période non précisée")
        with columns[index % 2]:
            st.markdown(f"""
            <div class="project-card">
                <div class="project-number">PROJET {index + 1:02d}</div>
                <div class="project-icon">{icon}</div>
                <div class="project-title">{e(title)}</div>
                <div class="project-context">{context}</div>
                <div class="project-date">{date}</div>
            </div>
            """, unsafe_allow_html=True)
            with st.expander("Découvrir le projet"):
                if item.get("description"):
                    st.markdown(item["description"])
                for bullet in item.get("bullets", []):
                    st.markdown(f"- {bullet}")
                if item.get("tools"):
                    st.caption(f"Outils : {item['tools']}")
                if item.get("link"):
                    st.link_button("Voir le projet", url(item["link"]))


def page_education_skills(data):
    st.subheader("Formation")
    for item in data.get("education", []):
        with st.container(border=True):
            st.markdown(f"**{item.get('degree', '')}**  \n{item.get('school', '')}")
            st.caption(meta_line(item))
    st.subheader("Compétences")
    for skill in data.get("skills", []):
        st.markdown(f"**{skill['group']}**  \n{skill['items']}")
    if data.get("languages"):
        st.subheader("Langues")
        st.markdown("  \n".join(f"{lang['name']} : {lang.get('level', '')}" for lang in data["languages"]))


def bullets_html(item):
    bullets = item.get("bullets") or []
    return "<ul>" + "".join(f"<li>{e(bullet)}</li>" for bullet in bullets) + "</ul>" if bullets else ""


def cv_entry(item, title, line2=""):
    tools = f'<div class="m">Outils : {e(item["tools"])}</div>' if item.get("tools") else ""
    subtitle = f"<br>{e(line2)}" if line2 else ""
    return (f'<div class="it"><b>{e(title)}</b>{subtitle}<div class="m">{e(meta_line(item))}</div>'
            f"{bullets_html(item)}{tools}</div>")


def render_cv(data):
    profile, public = data["profile"], data.get("public", {})
    contact = [profile.get("linkedin"), profile.get("city")]
    if public.get("show_email"):
        contact.insert(0, profile.get("email"))
    if public.get("show_phone"):
        contact.insert(0, profile.get("phone"))
    contact_html = "".join(f"<div>{e(value)}</div>" for value in contact if value)

    side = ""
    if profile.get("availability"):
        side += f"<h4>Disponibilité</h4><div>{e(profile['availability'])}</div>"
    if data.get("education"):
        side += "<h4>Formation</h4>" + "".join(cv_entry(item, item["degree"], item.get("school", "")) for item in data["education"])
    if data.get("skills"):
        side += "<h4>Compétences</h4>" + "".join(
            f'<div class="it"><b>{e(skill["group"])}</b><br>{e(skill["items"])}</div>' for skill in data["skills"])
    if data.get("languages"):
        side += "<h4>Langues</h4>" + "".join(
            f"<div>{e(lang['name'])} : {e(lang.get('level'))}</div>" for lang in data["languages"])

    main = ""
    if profile.get("summary"):
        main += f"<h4>Profil</h4><p>{e(profile['summary'])}</p>"
    if data.get("experiences"):
        main += "<h4>Expériences professionnelles</h4>" + "".join(
            cv_entry(item, item["role"], item.get("org", "")) for item in data["experiences"])
    if data.get("projects"):
        main += "<h4>Projets</h4>" + "".join(
            cv_entry({**item, "end": "", "place": ""}, item["title"], item.get("context", "")) for item in data["projects"])
    return (f'<div class="cv"><aside><h1>{e(profile.get("name"))}</h1>'
            f'<div class="tag">{e(profile.get("headline"))}</div>{contact_html}{side}</aside><main>{main}</main></div>')


def page_cv(data):
    if CV_PDF.exists():
        st.download_button("Télécharger mon CV (PDF)", CV_PDF.read_bytes(),
                           file_name="CV_Bineta_Diouf.pdf", mime="application/pdf", type="primary")
    st.markdown(render_cv(data), unsafe_allow_html=True)


FIELDS = {
    "experiences": [("role", "Poste"), ("org", "Organisation"), ("kind", "Type"), ("start", "Début"),
                    ("end", "Fin"), ("place", "Lieu"), ("bullets", "Missions (une par ligne)")],
    "projects": [("title", "Titre"), ("context", "Contexte"), ("start", "Date de début"),
                 ("end", "Date de fin"), ("tools", "Outils"), ("link", "Lien (facultatif)"),
                 ("description", "Description"), ("bullets", "Réalisations (une par ligne)")],
    "education": [("degree", "Diplôme"), ("school", "Établissement"), ("start", "Début"),
                  ("end", "Fin"), ("place", "Lieu")],
    "skills": [("group", "Rubrique"), ("items", "Compétences (séparées par des virgules)")],
    "languages": [("name", "Langue"), ("level", "Niveau")],
}
LABELS = {"experiences": "Expériences", "projects": "Projets", "education": "Formation",
          "skills": "Compétences", "languages": "Langues"}
TITLE = {"experiences": "role", "projects": "title", "education": "degree",
         "skills": "group", "languages": "name"}
LONG = {"description"}


def remove_item(section, index):
    del st.session_state.d[section][index]


def move_item(section, index, step):
    items = st.session_state.d[section]
    new_index = index + step
    if 0 <= new_index < len(items):
        items[index], items[new_index] = items[new_index], items[index]


def add_item(section):
    item = {"id": uuid.uuid4().hex[:8], **{key: "" for key, _ in FIELDS[section]}}
    if "bullets" in item:
        item["bullets"] = []
    st.session_state.d[section].append(item)


def editor(data):
    st.caption("Vos changements sont visibles tout de suite, mais ne sont pas enregistrés en ligne. "
               "Téléchargez data.json en bas du mode édition et remplacez le fichier dans GitHub.")
    tabs = st.tabs(["Profil", *LABELS.values(), "Confidentialité"])
    with tabs[0]:
        profile = data["profile"]
        fields = [("name", "Nom"), ("headline", "Accroche"), ("email", "E-mail"), ("phone", "Téléphone"),
                  ("linkedin", "Lien LinkedIn"), ("github", "Lien GitHub (facultatif)"),
                  ("website", "Site web (facultatif)"), ("city", "Ville"), ("availability", "Disponibilité")]
        for key, label in fields:
            profile[key] = st.text_input(label, profile.get(key, ""), key=f"profile_{key}")
        profile["summary"] = st.text_area("Résumé", profile.get("summary", ""), key="profile_summary")

    for tab, section in zip(tabs[1:-1], LABELS):
        with tab:
            for index, item in enumerate(data.get(section, [])):
                with st.expander(item.get(TITLE[section]) or "Sans titre"):
                    for key, label in FIELDS[section]:
                        widget_key = f"{section}_{item['id']}_{key}"
                        if key == "bullets":
                            value = st.text_area(label, "\n".join(item.get(key, [])), key=widget_key)
                            item[key] = [line.strip() for line in value.splitlines() if line.strip()]
                        elif key in LONG:
                            item[key] = st.text_area(label, item.get(key, ""), key=widget_key)
                        else:
                            item[key] = st.text_input(label, item.get(key, ""), key=widget_key)
                    col1, col2, col3 = st.columns(3)
                    col1.button("Monter", key=f"up_{section}_{item['id']}", on_click=move_item, args=(section, index, -1))
                    col2.button("Descendre", key=f"down_{section}_{item['id']}", on_click=move_item, args=(section, index, 1))
                    col3.button("Supprimer", key=f"remove_{section}_{item['id']}", on_click=remove_item, args=(section, index))
            st.button("Ajouter", key=f"add_{section}", on_click=add_item, args=(section,))

    with tabs[-1]:
        public = data.setdefault("public", {})
        public["show_email"] = st.checkbox("Afficher l'e-mail aux visiteurs", public.get("show_email", True))
        public["show_phone"] = st.checkbox("Afficher le téléphone aux visiteurs", public.get("show_phone", False))

    st.download_button("Télécharger data.json", json.dumps(data, ensure_ascii=False, indent=2),
                       file_name="data.json", mime="application/json", type="primary")


def admin_password():
    try:
        return str(st.secrets.get("ADMIN_PASSWORD", ""))
    except Exception:
        return ""


with st.sidebar:
    st.markdown("### Espace propriétaire")
    expected = admin_password()
    if not expected:
        st.caption("Mode édition désactivé : aucun mot de passe configuré.")
        is_admin = False
    else:
        given = st.text_input("Mot de passe", type="password")
        is_admin = bool(given) and hmac.compare_digest(given.encode(), expected.encode())
        if given and not is_admin:
            st.error("Mot de passe incorrect.")

if is_admin:
    with st.expander("Mode édition", expanded=True):
        editor(d)

header(d)
tab_about, tab_experiences, tab_projects, tab_education, tab_cv = st.tabs(
    ["À propos", "Expériences", "Projets", "Formation et compétences", "CV"])
with tab_about:
    page_about(d)
with tab_experiences:
    page_experiences(d)
with tab_projects:
    page_projects(d)
with tab_education:
    page_education_skills(d)
with tab_cv:
    page_cv(d)
