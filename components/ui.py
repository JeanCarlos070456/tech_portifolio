import streamlit as st


def render_section_title(title: str, subtitle: str | None = None) -> None:
    st.markdown(f'<div class="section-title">{title}</div>', unsafe_allow_html=True)
    if subtitle:
        st.markdown(f'<div class="section-subtitle">{subtitle}</div>', unsafe_allow_html=True)


def render_badges(items: list[str]) -> None:
    html = "".join([f'<span class="hero-badge">{item}</span>' for item in items])
    st.markdown(f'<div class="badge-wrap">{html}</div>', unsafe_allow_html=True)


def render_card(title: str, description: str, extra_html: str = "", card_class: str = "custom-card") -> None:
    st.markdown(
        f"""
        <div class="{card_class}">
            <div class="card-title">{title}</div>
            <div class="card-description">{description}</div>
            {extra_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_link_button(label: str, url: str, full_width: bool = False) -> None:
    width_class = "link-box full-width" if full_width else "link-box"
    st.markdown(
        f'<a class="{width_class}" href="{url}" target="_blank">{label}</a>',
        unsafe_allow_html=True,
    )
