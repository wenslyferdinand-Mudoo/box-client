{
  "brand": {
    "product_name": "Box Client",
    "design_personality": [
      "ultra-modern",
      "minimalist",
      "premium",
      "sober",
      "professional",
      "native-app-like on mobile",
      "Apple/Linear/Stripe/Notion/Raycast inspired"
    ],
    "north_star": "A dark-only command center that feels expensive, fast, and calm. Surfaces are graphite glass with precise borders; one refined neon accent is used sparingly for focus, selection, and key metrics."
  },

  "color_system": {
    "accent_choice": {
      "name": "Refined Cyan",
      "reason": "Cyan reads ‘real-time + precision’ (Linear/Stripe vibe) without feeling playful. It stays premium on deep blacks and works for charts, focus rings, and selection states.",
      "hex": "#2EF2E2",
      "hsl_hint": "170 86% 56%"
    },

    "tokens_css_variables": {
      "instructions": "Dark mode ONLY: remove light tokens usage in UI by forcing <html class=\"dark\"> and setting :root to dark values (do not rely on .dark override). Keep gradients decorative only (<=20% viewport).",
      "css": "@layer base {\n  :root {\n    /* Core backgrounds (deep black -> graphite) */\n    --background: 240 6% 4%;          /* #0A0A0C */\n    --foreground: 210 20% 96%;        /* near-white */\n\n    --surface-0: 240 6% 6%;           /* app chrome */\n    --surface-1: 240 6% 8%;           /* cards */\n    --surface-2: 240 6% 10%;          /* elevated */\n\n    /* Glass (lightweight) */\n    --glass: 240 6% 10% / 0.55;\n    --glass-strong: 240 6% 12% / 0.72;\n\n    /* Borders */\n    --border: 240 5% 18%;             /* subtle graphite */\n    --border-strong: 240 6% 26%;\n\n    /* Text */\n    --muted-foreground: 215 14% 70%;\n    --subtle-foreground: 215 10% 58%;\n\n    /* Accent (single neon) */\n    --accent: 170 86% 56%;            /* #2EF2E2 */\n    --accent-foreground: 240 6% 6%;\n    --accent-soft: 170 86% 56% / 0.14;\n    --accent-soft-2: 170 86% 56% / 0.22;\n\n    /* Semantic */\n    --success: 152 62% 52%;           /* emerald */\n    --warning: 38 92% 56%;            /* amber */\n    --danger: 0 78% 60%;              /* red */\n    --info: 205 90% 60%;              /* blue */\n\n    /* Shadcn compatibility */\n    --card: var(--surface-1);\n    --card-foreground: var(--foreground);\n    --popover: var(--surface-2);\n    --popover-foreground: var(--foreground);\n    --primary: var(--accent);\n    --primary-foreground: var(--accent-foreground);\n    --secondary: 240 6% 12%;\n    --secondary-foreground: var(--foreground);\n    --muted: 240 6% 12%;\n    --muted-foreground: var(--muted-foreground);\n    --destructive: var(--danger);\n    --destructive-foreground: 210 20% 96%;\n    --input: var(--border);\n    --ring: var(--accent);\n\n    /* Charts (dark-friendly, no purple) */\n    --chart-1: 170 86% 56%;\n    --chart-2: 205 90% 60%;\n    --chart-3: 152 62% 52%;\n    --chart-4: 38 92% 56%;\n    --chart-5: 0 78% 60%;\n\n    /* Radius */\n    --radius: 0.75rem;\n  }\n}\n"
    },

    "tailwind_usage_notes": {
      "bg": [
        "Use bg-background for page background",
        "Use bg-[hsl(var(--surface-1))] for cards",
        "Use border-border for hairline borders",
        "Use text-muted-foreground for secondary labels"
      ],
      "accent_usage": [
        "Accent is for: active nav item, primary CTA, focus ring, selected row, key KPI delta, notification dot",
        "Avoid using accent as large backgrounds; prefer accent-soft overlays"
      ]
    },

    "allowed_gradients_and_textures": {
      "rule": "Gradients are decorative only, max 20% viewport, never on text-heavy areas, never on small UI elements.",
      "hero_shell_gradient": "radial-gradient(900px circle at 20% 0%, rgba(46,242,226,0.10), transparent 55%), radial-gradient(700px circle at 90% 10%, rgba(255,255,255,0.06), transparent 60%)",
      "noise_overlay_css": ".noise::before{content:\"\";position:absolute;inset:0;background-image:url('https://images.pexels.com/photos/18599094/pexels-photo-18599094.jpeg?auto=compress&cs=tinysrgb&dpr=2&h=650&w=940');opacity:.06;mix-blend-mode:overlay;pointer-events:none;border-radius:inherit;}"
    }
  },

  "typography": {
    "font_pairing": {
      "primary": "Inter (preferred)",
      "fallback": "system-ui, -apple-system, BlinkMacSystemFont, 'SF Pro Display', 'SF Pro Text'",
      "notes": "Use Inter for everything. If you want SF Pro feel, keep letter-spacing tight and use tabular-nums for KPIs."
    },
    "google_fonts_import": "@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');",
    "scale": {
      "h1": "text-4xl sm:text-5xl lg:text-6xl font-semibold tracking-tight",
      "h2": "text-base md:text-lg font-medium text-muted-foreground",
      "section_title": "text-lg font-semibold tracking-tight",
      "kpi_value": "text-2xl md:text-3xl font-semibold tracking-tight tabular-nums",
      "body": "text-sm md:text-base leading-relaxed",
      "caption": "text-xs text-muted-foreground"
    },
    "french_ui_copy_tone": {
      "tone": ["direct", "professional", "short labels"],
      "examples": {
        "dashboard": "Tableau de bord",
        "clients": "Clients",
        "subscriptions": "Abonnements",
        "services": "Services",
        "reports": "Rapports",
        "analytics": "Analyses",
        "settings": "Paramètres",
        "empty_state": "Aucune donnée pour le moment"
      }
    }
  },

  "spacing_radius_shadow": {
    "spacing_scale_px": {
      "2": 8,
      "3": 12,
      "4": 16,
      "6": 24,
      "8": 32,
      "10": 40,
      "12": 48
    },
    "radius_scale": {
      "sm": "rounded-md (8px)",
      "md": "rounded-xl (12px)",
      "lg": "rounded-2xl (16px)"
    },
    "shadow_elevation": {
      "e1": "shadow-[0_1px_0_rgba(255,255,255,0.04),0_10px_30px_rgba(0,0,0,0.45)]",
      "e2": "shadow-[0_1px_0_rgba(255,255,255,0.06),0_18px_50px_rgba(0,0,0,0.55)]",
      "focus_glow": "ring-2 ring-[hsl(var(--accent))] ring-offset-0"
    },
    "glass_recipe_lightweight": {
      "card_class": "bg-[hsl(var(--glass))] border border-border/70 backdrop-blur-[6px]",
      "note": "Keep blur <= 6px for mobile perf. Use stronger glass only for modals/sheets."
    }
  },

  "layout_patterns": {
    "breakpoints": {
      "mobile": "<768px",
      "tablet": "768-1024px",
      "desktop": ">=1024px"
    },
    "app_shell": {
      "desktop": {
        "pattern": "Left sidebar (collapsible) + topbar + content",
        "sidebar_width": "w-[264px] expanded, w-[84px] collapsed",
        "content_padding": "p-4 md:p-6",
        "notes": "Sidebar stays fixed; content scrolls. Use ScrollArea for sidebar nav."
      },
      "mobile": {
        "pattern": "Topbar + content + bottom nav",
        "bottom_nav_height": "h-16",
        "notes": "Bottom nav is primary navigation on mobile; sidebar becomes Sheet/Drawer for secondary items."
      }
    },
    "auth_pages": {
      "pattern": "Centered card but NOT center-aligned text; left-aligned form labels and headings.",
      "background": "Deep black with subtle radial accent glow in corner + noise overlay.",
      "card": "Glass card with border + minimal shadow; include product mark and short value prop."
    },
    "dashboard_grid": {
      "pattern": "KPI row (2 cols mobile, 4 cols desktop) + charts + tables",
      "kpi_grid": "grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4",
      "secondary_grid": "grid grid-cols-1 lg:grid-cols-3 gap-6"
    },
    "master_detail": {
      "pattern": "Clients list (left) + detail (right) on desktop; stacked on mobile.",
      "desktop": "grid grid-cols-12 gap-6; list col-span-5, detail col-span-7",
      "mobile": "list first; detail opens via route or Drawer"
    }
  },

  "components": {
    "component_path": {
      "button": "/app/frontend/src/components/ui/button.jsx",
      "input": "/app/frontend/src/components/ui/input.jsx",
      "card": "/app/frontend/src/components/ui/card.jsx",
      "dialog_modal": "/app/frontend/src/components/ui/dialog.jsx",
      "drawer_sheet": "/app/frontend/src/components/ui/sheet.jsx and /app/frontend/src/components/ui/drawer.jsx",
      "toast": "/app/frontend/src/components/ui/sonner.jsx",
      "badge_tag": "/app/frontend/src/components/ui/badge.jsx",
      "avatar": "/app/frontend/src/components/ui/avatar.jsx",
      "dropdown": "/app/frontend/src/components/ui/dropdown-menu.jsx",
      "sidebar_nav": "Use Sheet + NavigationMenu/DropdownMenu + custom layout (no dedicated sidebar component present)",
      "bottom_nav": "Custom component using Button + Tooltip + Separator",
      "table": "/app/frontend/src/components/ui/table.jsx",
      "skeleton": "/app/frontend/src/components/ui/skeleton.jsx",
      "calendar": "/app/frontend/src/components/ui/calendar.jsx",
      "tabs": "/app/frontend/src/components/ui/tabs.jsx",
      "select": "/app/frontend/src/components/ui/select.jsx",
      "command_palette": "/app/frontend/src/components/ui/command.jsx"
    },

    "blueprints": {
      "button": {
        "variants": {
          "primary": {
            "classes": "bg-[hsl(var(--accent))] text-[hsl(var(--accent-foreground))] hover:bg-[hsl(var(--accent))]/90 focus-visible:ring-2 focus-visible:ring-[hsl(var(--accent))]",
            "micro_interaction": "On hover: subtle glow shadow; On press: scale-95 (Framer Motion or active:scale-[0.98])."
          },
          "secondary": {
            "classes": "bg-[hsl(var(--surface-2))] text-foreground border border-border hover:bg-[hsl(var(--surface-2))]/80",
            "micro_interaction": "Hover lifts 1px via shadow-e1; no glow."
          },
          "ghost": {
            "classes": "bg-transparent text-foreground hover:bg-white/5 border border-transparent hover:border-border/70",
            "micro_interaction": "Hover reveals border; keep minimal."
          },
          "destructive": {
            "classes": "bg-[hsl(var(--danger))] text-white hover:bg-[hsl(var(--danger))]/90",
            "micro_interaction": "Confirm dialogs required for destructive actions."
          }
        },
        "sizes": {
          "sm": "h-9 px-3 text-sm rounded-md",
          "md": "h-10 px-4 text-sm rounded-lg",
          "lg": "h-11 px-5 text-base rounded-xl"
        },
        "data_testid_examples": [
          "data-testid=\"auth-login-submit-button\"",
          "data-testid=\"clients-create-client-button\"",
          "data-testid=\"subscriptions-renew-now-button\""
        ]
      },

      "input": {
        "classes": "bg-[hsl(var(--surface-0))] border border-border/80 text-foreground placeholder:text-muted-foreground focus-visible:ring-2 focus-visible:ring-[hsl(var(--accent))] focus-visible:border-transparent",
        "states": {
          "error": "border-[hsl(var(--danger))]/70 focus-visible:ring-[hsl(var(--danger))]",
          "disabled": "opacity-60 cursor-not-allowed"
        },
        "data_testid_examples": [
          "data-testid=\"auth-email-input\"",
          "data-testid=\"auth-password-input\"",
          "data-testid=\"clients-search-input\""
        ]
      },

      "card": {
        "base": "rounded-2xl border border-border/70 bg-[hsl(var(--glass))] backdrop-blur-[6px]",
        "header": "px-5 pt-5",
        "content": "px-5 pb-5",
        "hover": "hover:border-border-strong/70 hover:shadow-[0_0_0_1px_rgba(46,242,226,0.08),0_18px_50px_rgba(0,0,0,0.55)]"
      },

      "modal_dialog": {
        "use": "Dialog for confirmations + forms; Sheet/Drawer for mobile create/edit flows.",
        "dialog_panel": "bg-[hsl(var(--glass-strong))] border border-border rounded-2xl shadow-e2 backdrop-blur-[8px]",
        "data_testid_examples": [
          "data-testid=\"confirm-delete-client-dialog\"",
          "data-testid=\"create-subscription-dialog\""
        ]
      },

      "toast": {
        "library": "sonner",
        "style": "Dark toast with subtle border; accent only for success/info icon.",
        "data_testid": "Wrap toast triggers with data-testid on the triggering button; toast content should include data-testid when critical (e.g., export success)."
      },

      "tag_badge": {
        "use": "Client classifications (VIP, fidèle, toxique, difficile).",
        "badge_style": "Use Badge with custom class: bg-white/5 border border-border/70 text-foreground; for colored tags use inline style with low alpha background.",
        "tag_color_rule": "Tag colors must be muted (alpha backgrounds) to preserve premium feel; avoid neon except for selected tag outline.",
        "data_testid_examples": [
          "data-testid=\"client-tag-vip\"",
          "data-testid=\"client-tag-toxic\""
        ]
      },

      "table_list_row": {
        "table_container": "rounded-2xl border border-border/70 bg-[hsl(var(--surface-1))] overflow-hidden",
        "row": "hover:bg-white/3",
        "selected_row": "bg-[hsl(var(--accent))]/10 outline outline-1 outline-[hsl(var(--accent))]/30",
        "density": "Use compact rows on mobile; allow horizontal scroll with ScrollArea.",
        "data_testid_examples": [
          "data-testid=\"clients-table\"",
          "data-testid=\"clients-table-row\"",
          "data-testid=\"subscriptions-table\""
        ]
      },

      "kpi_stat_card": {
        "pattern": "Title (muted) + value (tabular) + delta chip + sparkline placeholder",
        "delta_chip": "Use Badge: bg-[hsl(var(--accent))]/10 text-[hsl(var(--accent))] border border-[hsl(var(--accent))]/20",
        "data_testid_examples": [
          "data-testid=\"dashboard-kpi-mrr\"",
          "data-testid=\"dashboard-kpi-active-clients\""
        ]
      },

      "sidebar": {
        "desktop": {
          "container": "hidden lg:flex lg:fixed lg:inset-y-0 lg:w-[264px] bg-[hsl(var(--surface-0))] border-r border-border/70",
          "nav_item": "flex items-center gap-3 rounded-xl px-3 py-2 text-sm text-muted-foreground hover:text-foreground hover:bg-white/5",
          "active": "text-foreground bg-[hsl(var(--accent))]/10 border border-[hsl(var(--accent))]/20"
        },
        "mobile": {
          "pattern": "Use Sheet from left for secondary navigation; primary nav is bottom bar.",
          "trigger": "Icon button in topbar"
        },
        "data_testid_examples": [
          "data-testid=\"app-sidebar\"",
          "data-testid=\"app-sidebar-nav-dashboard\""
        ]
      },

      "bottom_nav_mobile": {
        "container": "fixed bottom-0 left-0 right-0 z-50 border-t border-border/70 bg-[hsl(var(--surface-0))]/90 backdrop-blur-[6px]",
        "item": "flex flex-col items-center justify-center gap-1 py-2 text-xs text-muted-foreground",
        "active": "text-[hsl(var(--accent))]",
        "data_testid_examples": [
          "data-testid=\"mobile-bottom-nav\"",
          "data-testid=\"mobile-nav-clients\""
        ]
      },

      "topbar": {
        "container": "sticky top-0 z-40 border-b border-border/70 bg-[hsl(var(--surface-0))]/80 backdrop-blur-[6px]",
        "left": "Product mark + page title",
        "right": "Command palette trigger, notifications, avatar",
        "data_testid_examples": [
          "data-testid=\"topbar-command-trigger\"",
          "data-testid=\"topbar-notifications-button\"",
          "data-testid=\"topbar-user-menu\""
        ]
      },

      "empty_state": {
        "pattern": "Icon + title + 1-line guidance + primary CTA",
        "container": "rounded-2xl border border-dashed border-border/70 bg-white/2 p-8 text-left",
        "data_testid_examples": [
          "data-testid=\"clients-empty-state\"",
          "data-testid=\"subscriptions-empty-state\""
        ]
      },

      "skeleton": {
        "use": "Dashboard loading, table loading, detail panel loading",
        "style": "Use Skeleton with bg-white/5 and animate-pulse; keep subtle.",
        "data_testid": "data-testid=\"dashboard-loading-skeleton\""
      }
    }
  },

  "motion": {
    "principles": [
      "Fast, premium: motion should confirm actions, not entertain.",
      "Use spring for small elements (buttons/cards), ease-out for page transitions.",
      "Respect prefers-reduced-motion."
    ],
    "durations_ms": {
      "hover": 160,
      "press": 90,
      "drawer": 220,
      "page": 240
    },
    "easings": {
      "standard": "cubic-bezier(0.2, 0.8, 0.2, 1)",
      "out": "cubic-bezier(0.16, 1, 0.3, 1)"
    },
    "micro_interactions": {
      "buttons": "hover: brightness-110; active: translate-y-[1px] (or scale 0.98).",
      "cards": "hover: border becomes slightly stronger + subtle shadow-e1.",
      "nav": "active item has accent-soft background; on hover show faint accent border.",
      "tables": "row hover highlight; selected row uses accent-soft + outline."
    },
    "recommended_library": {
      "name": "framer-motion",
      "install": "npm i framer-motion",
      "usage": "Use for KPI entrance (stagger), drawer transitions, and subtle hover scale. Avoid animating layout on every render."
    }
  },

  "data_visualization": {
    "library": {
      "name": "recharts",
      "install": "npm i recharts",
      "notes": "Use CSS variables for stroke/fill. Keep charts minimal: thin gridlines, muted axes, accent for primary series only."
    },
    "chart_style": {
      "grid": "stroke: rgba(255,255,255,0.06)",
      "axis": "tick fill: rgba(255,255,255,0.55)",
      "primary_series": "stroke: hsl(var(--chart-1))",
      "secondary_series": "stroke: hsl(var(--chart-2))",
      "tooltip": "bg: hsl(var(--surface-2)); border: 1px solid rgba(255,255,255,0.08)"
    }
  },

  "iconography": {
    "library": "lucide-react",
    "rules": [
      "Use 18-20px icons in nav; 16px in buttons; 14px in dense tables.",
      "Stroke width 1.75 for premium feel.",
      "No emoji icons."
    ]
  },

  "pwa_ready_ui_notes": {
    "install_prompt": "Provide a subtle toast/banner when installable; do not block UI.",
    "safe_area": "On iOS, bottom nav must respect safe-area-inset-bottom (pb-[env(safe-area-inset-bottom)]).",
    "offline": "Empty states should mention offline gracefully (French copy)."
  },

  "image_urls": {
    "background_textures": [
      {
        "url": "https://images.pexels.com/photos/18599094/pexels-photo-18599094.jpeg?auto=compress&cs=tinysrgb&dpr=2&h=650&w=940",
        "usage": "Noise/grain overlay for auth background + subtle section texture",
        "notes": "Use opacity 0.04–0.08 with mix-blend-mode: overlay"
      },
      {
        "url": "https://images.unsplash.com/photo-1707209856577-eeea3627f8bf?crop=entropy&cs=srgb&fm=jpg&ixlib=rb-4.1.0&q=85",
        "usage": "Optional blurred cyan/teal abstract for decorative hero glow (auth only)",
        "notes": "Use as background-image with heavy blur + low opacity; keep under 20% viewport"
      }
    ]
  },

  "accessibility": {
    "requirements": [
      "WCAG AA contrast in dark mode: avoid low-contrast gray-on-gray.",
      "Visible focus: ring-2 with accent on all interactive elements.",
      "Keyboard navigation: ensure menus/dialogs trap focus (shadcn handles most).",
      "prefers-reduced-motion: disable entrance animations and hover scales."
    ]
  },

  "instructions_to_main_agent": [
    "Dark-only: set <html class=\"dark\"> permanently; remove any theme toggle UI.",
    "Update /app/frontend/src/index.css: replace :root tokens with the dark-only tokens above (do not keep light defaults).",
    "Remove centered layout from App.css (currently .App-header centers). Use app shell layout instead.",
    "Use shadcn components from /src/components/ui (JS files). Do not introduce raw HTML dropdowns/calendars/toasts.",
    "Every interactive element and key info must include data-testid in kebab-case.",
    "Use accent (#2EF2E2) sparingly: selection, focus, primary CTA, key KPI. No purple.",
    "Glassmorphism must be LIGHT: backdrop-blur <= 6px on cards; <= 8px on modals only.",
    "Mobile-first: implement bottom nav for primary modules; sidebar for desktop/tablet.",
    "Charts: use Recharts with CSS variables; keep axes muted and series thin."
  ],

  "General UI UX Design Guidelines": [
    "- You must **not** apply universal transition. Eg: `transition: all`. This results in breaking transforms. Always add transitions for specific interactive elements like button, input excluding transforms",
    "- You must **not** center align the app container, ie do not add `.App { text-align: center; }` in the css file. This disrupts the human natural reading flow of text",
    "- NEVER: use AI assistant Emoji characters like`🤖🧠💭💡🔮🎯📚🎭🎬🎪🎉🎊🎁🎀🎂🍰🎈🎨🎰💰💵💳🏦💎🪙💸🤑📊📈📉💹🔢🏆🥇 etc for icons. Always use **FontAwesome cdn** or **lucid-react** library already installed in the package.json",
    "\n **GRADIENT RESTRICTION RULE**\nNEVER use dark/saturated gradient combos (e.g., purple/pink) on any UI element.  Prohibited gradients: blue-500 to purple 600, purple 500 to pink-500, green-500 to blue-500, red to pink etc\nNEVER use dark gradients for logo, testimonial, footer etc\nNEVER let gradients cover more than 20% of the viewport.\nNEVER apply gradients to text-heavy content or reading areas.\nNEVER use gradients on small UI elements (<100px width).\nNEVER stack multiple gradient layers in the same viewport.\n\n**ENFORCEMENT RULE:**\n    • Id gradient area exceeds 20% of viewport OR affects readability, **THEN** use solid colors\n\n**How and where to use:**\n   • Section backgrounds (not content backgrounds)\n   • Hero section header content. Eg: dark to light to dark color\n   • Decorative overlays and accent elements only\n   • Hero section with 2-3 mild color\n   • Gradients creation can be done for any angle say horizontal, vertical or diagonal\n\n- For AI chat, voice application, **do not use purple color. Use color like light green, ocean blue, peach orange etc**\n\n</Font Guidelines>\n\n- Every interaction needs micro-animations - hover states, transitions, parallax effects, and entrance animations. Static = dead. \n   \n- Use 2-3x more spacing than feels comfortable. Cramped designs look cheap.\n\n- Subtle grain textures, noise overlays, custom cursors, selection states, and loading animations: separates good from extraordinary.\n   \n- Before generating UI, infer the visual style from the problem statement (palette, contrast, mood, motion) and immediately instantiate it by setting global design tokens (primary, secondary/accent, background, foreground, ring, state colors), rather than relying on any library defaults. Don't make the background dark as a default step, always understand problem first and define colors accordingly\n    Eg: - if it implies playful/energetic, choose a colorful scheme\n           - if it implies monochrome/minimal, choose a black–white/neutral scheme\n\n**Component Reuse:**\n\t- Prioritize using pre-existing components from src/components/ui when applicable\n\t- Create new components that match the style and conventions of existing components when needed\n\t- Examine existing components to understand the project's component patterns before creating new ones\n\n**IMPORTANT**: Do not use HTML based component like dropdown, calendar, toast etc. You **MUST** always use `/app/frontend/src/components/ui/ ` only as a primary components as these are modern and stylish component\n\n**Best Practices:**\n\t- Use Shadcn/UI as the primary component library for consistency and accessibility\n\t- Import path: ./components/[component-name]\n\n**Export Conventions:**\n\t- Components MUST use named exports (export const ComponentName = ...)\n\t- Pages MUST use default exports (export default function PageName() {...})\n\n**Toasts:**\n  - Use `sonner` for toasts\"\n  - Sonner component are located in `/app/src/components/ui/sonner.tsx`\n\nUse 2–4 color gradients, subtle textures/noise overlays, or CSS-based noise to avoid flat visuals."
  ]
}
