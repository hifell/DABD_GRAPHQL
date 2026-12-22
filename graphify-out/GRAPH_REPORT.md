# Graph Report - DABD_GRAPHQL  (2026-12-22)

## Corpus Check
- 184 files · ~61,436 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 1492 nodes · 2972 edges · 180 communities (82 shown, 98 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 222 edges (avg confidence: 0.53)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `5c697b05`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- CLAUDE.md
- cn
- Frontend/src/app/components/ui/sidebar.tsx
- src/app/components/ui/sidebar.tsx
- types.py
- src/app/routes.tsx
- Laporan Studi Kasus: Migrasi REST API ke GraphQL
- ApplicationsQuery
- Frontend/package.json
- AuthMutation
- AdminMutation
- api.ts
- dependencies
- Frontend/src/app/components/ui/alert-dialog.tsx
- src/app/components/ui/alert-dialog.tsx
- JobsQuery
- graphql.ts
- User
- Frontend/src/app/pages/ApplicantDashboard.tsx
- Frontend/src/app/components/ui/utils.ts
- src/app/components/ui/utils.ts
- schemas.py
- Frontend/src/app/components/ui/command.tsx
- src/app/components/ui/command.tsx
- database.py
- schema.py
- routes/admin.py
- Frontend/src/app/components/ui/menubar.tsx
- src/app/components/ui/menubar.tsx
- graphqlRequest
- graphqlMutation
- Frontend/src/app/components/ui/context-menu.tsx
- Frontend/src/app/components/ui/dropdown-menu.tsx
- package.json
- src/app/pages/ApplicantDashboard.tsx
- src/app/components/ui/context-menu.tsx
- routes/applications.py
- dependencies
- Frontend/src/app/routes.tsx
- Frontend/src/app/components/ui/carousel.tsx
- Frontend/src/app/components/ui/form.tsx
- src/app/components/ui/carousel.tsx
- src/app/components/ui/form.tsx
- Frontend/src/app/components/ui/chart.tsx
- Frontend/src/app/components/ui/select.tsx
- src/app/components/ui/chart.tsx
- src/app/components/ui/drawer.tsx
- src/app/components/ui/select.tsx
- routes/jobs.py
- Frontend/src/app/components/ui/navigation-menu.tsx
- Frontend/src/app/pages/JobSeekerRegisterPage.tsx
- src/app/components/ui/navigation-menu.tsx
- devDependencies
- routes/auth.py
- Frontend/src/app/components/ui/toggle-group.tsx
- src/app/components/ui/toggle-group.tsx
- Button
- Button
- KerjoLe Platform
- Frontend/src/app/components/ui/alert.tsx
- Frontend/src/app/pages/JobDetailPage.tsx
- peerDependenciesMeta
- src/app/components/ui/alert.tsx
- Backend/vercel.json
- vercel.json
- KerjoLe Backend
- KerjoLe Frontend
- Frontend/vercel.json
- canvas-confetti
- class-variance-authority
- clsx
- cmdk
- date-fns
- embla-carousel-react
- @emotion/react
- @emotion/styled
- graphql
- input-otp
- motion
- @mui/material
- next-themes
- @popperjs/core
- @radix-ui/react-accordion
- @radix-ui/react-alert-dialog
- @radix-ui/react-aspect-ratio
- @radix-ui/react-avatar
- @radix-ui/react-collapsible
- @radix-ui/react-context-menu
- @radix-ui/react-dialog
- @radix-ui/react-dropdown-menu
- @radix-ui/react-hover-card
- @radix-ui/react-label
- @radix-ui/react-menubar
- @radix-ui/react-navigation-menu
- @radix-ui/react-popover
- @radix-ui/react-scroll-area
- @radix-ui/react-select
- @radix-ui/react-separator
- @radix-ui/react-slider
- @radix-ui/react-switch
- @radix-ui/react-tabs
- @radix-ui/react-toggle
- @radix-ui/react-tooltip
- react-day-picker
- react-dnd
- react-dnd-html5-backend
- react-hook-form
- react-popper
- react-resizable-panels
- react-responsive-masonry
- react-router
- react-slick
- recharts
- sonner
- tailwind-merge
- tw-animate-css
- @urql/core
- vaul
- canvas-confetti
- class-variance-authority
- cmdk
- date-fns
- embla-carousel-react
- @emotion/styled
- input-otp
- lucide-react
- motion
- @mui/icons-material
- next-themes
- @popperjs/core
- @radix-ui/react-accordion
- @radix-ui/react-alert-dialog
- @radix-ui/react-aspect-ratio
- @radix-ui/react-avatar
- @radix-ui/react-collapsible
- @radix-ui/react-context-menu
- @radix-ui/react-hover-card
- @radix-ui/react-label
- @radix-ui/react-menubar
- @radix-ui/react-navigation-menu
- @radix-ui/react-progress
- @radix-ui/react-radio-group
- @radix-ui/react-scroll-area
- @radix-ui/react-select
- @radix-ui/react-separator
- @radix-ui/react-slider
- @radix-ui/react-slot
- @radix-ui/react-switch
- @radix-ui/react-toggle-group
- react-day-picker
- react-dnd
- react-dnd-html5-backend
- react-popper
- react-router
- react-slick
- recharts
- sonner
- tailwind-merge
- tw-animate-css
- vaul
- demo.sh
- @mui/icons-material
- @radix-ui/react-checkbox

## God Nodes (most connected - your core abstractions)
1. `cn()` - 223 edges
2. `cn()` - 223 edges
3. `User` - 57 edges
4. `ProfileMutation` - 38 edges
5. `ProfileQuery` - 34 edges
6. `AdminMutation` - 23 edges
7. `ApplicationsQuery` - 23 edges
8. `ApplicationsMutation` - 22 edges
9. `JobsQuery` - 22 edges
10. `AuthMutation` - 21 edges

## Surprising Connections (you probably didn't know these)
- `AdminQuery` --uses--> `MessageResponse`  [INFERRED]
  Backend/app/graphql/resolvers/admin.py → Backend/app/graphql/types.py
- `AdminQuery` --uses--> `Company`  [INFERRED]
  Backend/app/graphql/resolvers/admin.py → Backend/app/models/models.py
- `AdminQuery` --uses--> `Job`  [INFERRED]
  Backend/app/graphql/resolvers/admin.py → Backend/app/models/models.py
- `AdminQuery` --uses--> `JobStatus`  [INFERRED]
  Backend/app/graphql/resolvers/admin.py → Backend/app/models/models.py
- `AdminQuery` --uses--> `User`  [INFERRED]
  Backend/app/graphql/resolvers/admin.py → Backend/app/models/models.py

## Import Cycles
- None detected.

## Communities (180 total, 98 thin omitted)

### Community 0 - "CLAUDE.md"
Cohesion: 0.05
Nodes (48): AccordionContent(), AccordionItem(), AccordionTrigger(), Avatar(), AvatarFallback(), AvatarImage(), BreadcrumbEllipsis(), BreadcrumbItem() (+40 more)

### Community 1 - "cn"
Cohesion: 0.06
Nodes (42): Avatar(), AvatarFallback(), AvatarImage(), BreadcrumbEllipsis(), BreadcrumbItem(), BreadcrumbLink(), BreadcrumbList(), BreadcrumbPage() (+34 more)

### Community 2 - "Frontend/src/app/components/ui/sidebar.tsx"
Cohesion: 0.05
Nodes (42): Input(), Separator(), Sheet(), SheetContent(), SheetDescription(), SheetFooter(), SheetHeader(), SheetOverlay() (+34 more)

### Community 3 - "src/app/components/ui/sidebar.tsx"
Cohesion: 0.05
Nodes (41): Separator(), Sheet(), SheetContent(), SheetDescription(), SheetFooter(), SheetHeader(), SheetOverlay(), SheetTitle() (+33 more)

### Community 4 - "types.py"
Cohesion: 0.14
Nodes (32): get_current_user(), ProfileMutation, ProfileQuery, Info, require_user_role(), ApplicationBasicType, ApplicationStatus, CertificateInput (+24 more)

### Community 5 - "src/app/routes.tsx"
Cohesion: 0.11
Nodes (11): App(), Footer(), Navbar(), CompanyRegisterPage(), JobListingPage(), Certificate, Project, Skill (+3 more)

### Community 6 - "Laporan Studi Kasus: Migrasi REST API ke GraphQL"
Cohesion: 0.06
Nodes (32): 1.1 REST API: Fixed Endpoint Structure, 1.2 GraphQL: Selective Field Retrieval, 1.3 Analisis Aplikasi Nyata, 1. Pola Pengambilan Data (Data Fetching), 1. Pola Pengambilan Data (Data Fetching), 2.1 REST API: N+1 Request Problem, 2.2 GraphQL: Single Endpoint untuk Semua, 2.3 Perbandingan Request Count (+24 more)

### Community 7 - "ApplicationsQuery"
Cohesion: 0.21
Nodes (19): ApplicationType, ApplicationsMutation, ApplicationsQuery, get_current_user(), Application, Info, require_role(), serialize_application() (+11 more)

### Community 8 - "Frontend/package.json"
Cohesion: 0.07
Nodes (29): devDependencies, tailwindcss, @tailwindcss/vite, vite, @vitejs/plugin-react, react, react-dom, tailwindcss (+21 more)

### Community 9 - "AuthMutation"
Cohesion: 0.16
Nodes (22): AuthMutation, AuthQuery, get_current_user_id(), get_current_user_role(), Info, user_to_graphql(), CompanyType, LoginInput (+14 more)

### Community 10 - "AdminMutation"
Cohesion: 0.24
Nodes (15): AdminMutation, AdminQuery, get_current_user(), Info, Job, require_admin(), serialize_company(), serialize_job() (+7 more)

### Community 11 - "api.ts"
Cohesion: 0.08
Nodes (24): adminApi, Application, applicationsApi, authApi, CompanyForAdmin, getToken(), isLoggedIn(), Job (+16 more)

### Community 12 - "dependencies"
Cohesion: 0.07
Nodes (27): dependencies, clsx, @emotion/react, @mui/icons-material, @mui/material, @radix-ui/react-dialog, @radix-ui/react-dropdown-menu, @radix-ui/react-popover (+19 more)

### Community 13 - "Frontend/src/app/components/ui/alert-dialog.tsx"
Cohesion: 0.09
Nodes (19): AlertDialogAction(), AlertDialogCancel(), AlertDialogContent(), AlertDialogDescription(), AlertDialogFooter(), AlertDialogHeader(), AlertDialogOverlay(), AlertDialogTitle() (+11 more)

### Community 14 - "src/app/components/ui/alert-dialog.tsx"
Cohesion: 0.10
Nodes (18): AlertDialogAction(), AlertDialogCancel(), AlertDialogContent(), AlertDialogDescription(), AlertDialogFooter(), AlertDialogHeader(), AlertDialogOverlay(), AlertDialogTitle() (+10 more)

### Community 15 - "JobsQuery"
Cohesion: 0.18
Nodes (22): get_current_user(), job_to_graphql(), JobsMutation, JobsQuery, Info, Job, require_role(), CompanyJobsResponse (+14 more)

### Community 16 - "graphql.ts"
Cohesion: 0.15
Nodes (14): ADD_SOFT_SKILL, ApplicationType, client, CLOSE_JOB, CvUploadResponse, GET_MY_COMPANY_JOBS, GET_MY_SKILLS, graphqlMutation() (+6 more)

### Community 17 - "User"
Cohesion: 0.18
Nodes (26): SoftSkill, User, me(), me_company(), user_to_dict(), add_certificate(), add_project(), add_soft_skill() (+18 more)

### Community 18 - "Frontend/src/app/pages/ApplicantDashboard.tsx"
Cohesion: 0.12
Nodes (16): Slider(), ApplicantDashboard(), Application, Certificate, Project, Skill, ADD_CERTIFICATE, ADD_PROJECT (+8 more)

### Community 20 - "src/app/components/ui/utils.ts"
Cohesion: 0.07
Nodes (13): Alert(), AlertDescription(), AlertTitle(), alertVariants, Checkbox(), HoverCardContent(), PopoverContent(), Progress() (+5 more)

### Community 21 - "schemas.py"
Cohesion: 0.15
Nodes (23): login(), Session, register_company(), register_user(), ApplicantCertificateDetail, ApplicantProjectDetail, ApplicantSkillDetail, ApplicationOut (+15 more)

### Community 22 - "Frontend/src/app/components/ui/command.tsx"
Cohesion: 0.12
Nodes (14): Command(), CommandGroup(), CommandInput(), CommandItem(), CommandList(), CommandSeparator(), CommandShortcut(), Dialog() (+6 more)

### Community 23 - "src/app/components/ui/command.tsx"
Cohesion: 0.12
Nodes (14): Command(), CommandGroup(), CommandInput(), CommandItem(), CommandList(), CommandSeparator(), CommandShortcut(), Dialog() (+6 more)

### Community 24 - "database.py"
Cohesion: 0.21
Nodes (10): get_db(), get_context(), get_or_create_user(), init_database(), Session, startup_event(), get_current_user(), Session (+2 more)

### Community 25 - "schema.py"
Cohesion: 0.28
Nodes (12): get_current_user(), Info, require_admin(), SkillsMutation, SkillsQuery, Mutation, Query, SkillCreateInput (+4 more)

### Community 26 - "routes/admin.py"
Cohesion: 0.26
Nodes (16): get_user(), list_users(), lock_user(), pending_companies(), pending_jobs(), Job, Session, reject_company() (+8 more)

### Community 27 - "Frontend/src/app/components/ui/menubar.tsx"
Cohesion: 0.12
Nodes (11): Menubar(), MenubarCheckboxItem(), MenubarContent(), MenubarItem(), MenubarLabel(), MenubarRadioItem(), MenubarSeparator(), MenubarShortcut() (+3 more)

### Community 28 - "src/app/components/ui/menubar.tsx"
Cohesion: 0.12
Nodes (11): Menubar(), MenubarCheckboxItem(), MenubarContent(), MenubarItem(), MenubarLabel(), MenubarRadioItem(), MenubarSeparator(), MenubarShortcut() (+3 more)

### Community 29 - "graphqlRequest"
Cohesion: 0.23
Nodes (12): AdminNavbar(), Navbar(), AddJobPage(), CompanyDashboard(), clearAuth(), CREATE_JOB, GET_SKILLS, graphqlRequest() (+4 more)

### Community 30 - "graphqlMutation"
Cohesion: 0.22
Nodes (23): Path, _admin_pending(), _admin_users(), _apply_job(), _daftar_pelamar(), _detail_lowongan(), _detail_pelamar(), _kelola_lowongan() (+15 more)

### Community 31 - "Frontend/src/app/components/ui/context-menu.tsx"
Cohesion: 0.12
Nodes (9): ContextMenuCheckboxItem(), ContextMenuContent(), ContextMenuItem(), ContextMenuLabel(), ContextMenuRadioItem(), ContextMenuSeparator(), ContextMenuShortcut(), ContextMenuSubContent() (+1 more)

### Community 32 - "Frontend/src/app/components/ui/dropdown-menu.tsx"
Cohesion: 0.12
Nodes (9): DropdownMenuCheckboxItem(), DropdownMenuContent(), DropdownMenuItem(), DropdownMenuLabel(), DropdownMenuRadioItem(), DropdownMenuSeparator(), DropdownMenuShortcut(), DropdownMenuSubContent() (+1 more)

### Community 33 - "package.json"
Cohesion: 0.12
Nodes (15): react, react-dom, name, vite, peerDependencies, react, react-dom, pnpm (+7 more)

### Community 34 - "src/app/pages/ApplicantDashboard.tsx"
Cohesion: 0.18
Nodes (11): Badge(), badgeVariants, Input(), Tabs(), TabsContent(), TabsList(), TabsTrigger(), Application (+3 more)

### Community 35 - "src/app/components/ui/context-menu.tsx"
Cohesion: 0.12
Nodes (9): ContextMenuCheckboxItem(), ContextMenuContent(), ContextMenuItem(), ContextMenuLabel(), ContextMenuRadioItem(), ContextMenuSeparator(), ContextMenuShortcut(), ContextMenuSubContent() (+1 more)

### Community 36 - "routes/applications.py"
Cohesion: 0.38
Nodes (10): apply_job(), get_application_detail(), my_applications(), Application, Session, ranked_candidates(), Serialize application with full applicant profile details, serialize_application() (+2 more)

### Community 37 - "dependencies"
Cohesion: 0.13
Nodes (15): dependencies, class-variance-authority, lucide-react, @radix-ui/react-checkbox, @radix-ui/react-progress, @radix-ui/react-radio-group, @radix-ui/react-slot, @radix-ui/react-toggle-group (+7 more)

### Community 38 - "Frontend/src/app/routes.tsx"
Cohesion: 0.13
Nodes (12): App(), Footer(), SelectionStatus, JobListingPage(), salary(), RegisterSelectionPage(), router, GET_APPLICATION_DETAIL (+4 more)

### Community 39 - "Frontend/src/app/components/ui/carousel.tsx"
Cohesion: 0.19
Nodes (13): Carousel(), CarouselApi, CarouselContent(), CarouselContext, CarouselContextProps, CarouselItem(), CarouselNext(), CarouselOptions (+5 more)

### Community 40 - "Frontend/src/app/components/ui/form.tsx"
Cohesion: 0.20
Nodes (11): FormControl(), FormDescription(), FormFieldContext, FormFieldContextValue, FormItem(), FormItemContext, FormItemContextValue, FormLabel() (+3 more)

### Community 41 - "src/app/components/ui/carousel.tsx"
Cohesion: 0.19
Nodes (13): Carousel(), CarouselApi, CarouselContent(), CarouselContext, CarouselContextProps, CarouselItem(), CarouselNext(), CarouselOptions (+5 more)

### Community 42 - "src/app/components/ui/form.tsx"
Cohesion: 0.20
Nodes (11): FormControl(), FormDescription(), FormFieldContext, FormFieldContextValue, FormItem(), FormItemContext, FormItemContextValue, FormLabel() (+3 more)

### Community 43 - "Frontend/src/app/components/ui/chart.tsx"
Cohesion: 0.25
Nodes (9): ChartConfig, ChartContainer(), ChartContext, ChartContextProps, ChartLegendContent(), ChartTooltipContent(), getPayloadConfigFromPayload(), THEMES (+1 more)

### Community 44 - "Frontend/src/app/components/ui/select.tsx"
Cohesion: 0.18
Nodes (7): SelectContent(), SelectItem(), SelectLabel(), SelectScrollDownButton(), SelectScrollUpButton(), SelectSeparator(), SelectTrigger()

### Community 45 - "src/app/components/ui/chart.tsx"
Cohesion: 0.25
Nodes (9): ChartConfig, ChartContainer(), ChartContext, ChartContextProps, ChartLegendContent(), ChartTooltipContent(), getPayloadConfigFromPayload(), THEMES (+1 more)

### Community 46 - "src/app/components/ui/drawer.tsx"
Cohesion: 0.18
Nodes (6): DrawerContent(), DrawerDescription(), DrawerFooter(), DrawerHeader(), DrawerOverlay(), DrawerTitle()

### Community 47 - "src/app/components/ui/select.tsx"
Cohesion: 0.13
Nodes (16): Badge(), badgeVariants, Tabs(), TabsContent(), TabsList(), TabsTrigger(), GET_PENDING_COMPANIES, GET_PENDING_JOBS (+8 more)

### Community 48 - "routes/jobs.py"
Cohesion: 0.47
Nodes (9): close_job(), create_job(), get_job_detail(), list_published_jobs(), my_company_jobs(), Job, Session, recommended_jobs() (+1 more)

### Community 49 - "Frontend/src/app/components/ui/navigation-menu.tsx"
Cohesion: 0.22
Nodes (9): NavigationMenu(), NavigationMenuContent(), NavigationMenuIndicator(), NavigationMenuItem(), NavigationMenuLink(), NavigationMenuList(), NavigationMenuTrigger(), navigationMenuTriggerStyle (+1 more)

### Community 50 - "Frontend/src/app/pages/JobSeekerRegisterPage.tsx"
Cohesion: 0.31
Nodes (8): JobSeekerRegisterPage(), LoginPage(), getDashboardPath(), LOGIN, LoginResponse, REGISTER_USER, RegisterUserResponse, setAuth()

### Community 51 - "src/app/components/ui/navigation-menu.tsx"
Cohesion: 0.22
Nodes (9): NavigationMenu(), NavigationMenuContent(), NavigationMenuIndicator(), NavigationMenuItem(), NavigationMenuLink(), NavigationMenuList(), NavigationMenuTrigger(), navigationMenuTriggerStyle (+1 more)

### Community 52 - "devDependencies"
Cohesion: 0.22
Nodes (9): devDependencies, tailwindcss, @tailwindcss/vite, vite, @vitejs/plugin-react, tailwindcss, @tailwindcss/vite, vite (+1 more)

### Community 53 - "routes/auth.py"
Cohesion: 0.43
Nodes (7): require_role(), create_skill(), deactivate_skill(), list_skills(), Session, serialize_skill(), Skill

### Community 54 - "Frontend/src/app/components/ui/toggle-group.tsx"
Cohesion: 0.43
Nodes (5): ToggleGroup(), ToggleGroupContext, ToggleGroupItem(), Toggle(), toggleVariants

### Community 55 - "src/app/components/ui/toggle-group.tsx"
Cohesion: 0.43
Nodes (5): ToggleGroup(), ToggleGroupContext, ToggleGroupItem(), Toggle(), toggleVariants

### Community 56 - "Button"
Cohesion: 0.33
Nodes (5): Button, Design system guidelines, General guidelines, Usage, Variants

### Community 57 - "Button"
Cohesion: 0.33
Nodes (5): Button, Design system guidelines, General guidelines, Usage, Variants

### Community 58 - "KerjoLe Platform"
Cohesion: 0.33
Nodes (5): Akun Demo, Catatan, Jalankan Backend, Jalankan Frontend, KerjoLe Platform

### Community 59 - "Frontend/src/app/components/ui/alert.tsx"
Cohesion: 0.50
Nodes (4): Alert(), AlertDescription(), AlertTitle(), alertVariants

### Community 60 - "Frontend/src/app/pages/JobDetailPage.tsx"
Cohesion: 0.50
Nodes (4): JobDetailPage(), APPLY_JOB, GET_JOB, getToken()

### Community 61 - "peerDependenciesMeta"
Cohesion: 0.40
Nodes (5): peerDependenciesMeta, react, react-dom, optional, optional

### Community 62 - "src/app/components/ui/alert.tsx"
Cohesion: 0.40
Nodes (3): AccordionContent(), AccordionItem(), AccordionTrigger()

### Community 63 - "Backend/vercel.json"
Cohesion: 0.50
Nodes (3): builds, routes, version

### Community 66 - "vercel.json"
Cohesion: 0.50
Nodes (3): builds, rewrites, version

### Community 71 - "class-variance-authority"
Cohesion: 0.40
Nodes (3): InputOTP(), InputOTPGroup(), InputOTPSlot()

## Knowledge Gaps
- **269 isolated node(s):** `ApplicationStatus`, `RequiredSkillInput`, `JobSearchInput`, `version`, `builds` (+264 more)
  These have ≤1 connection - possible missing edges or undocumented components.
- **98 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `cn()` connect `cn` to `Frontend/src/app/components/ui/dropdown-menu.tsx`, `Frontend/src/app/components/ui/sidebar.tsx`, `@mui/icons-material`, `Frontend/src/app/components/ui/carousel.tsx`, `Frontend/src/app/components/ui/form.tsx`, `Frontend/src/app/components/ui/menubar.tsx`, `Frontend/src/app/components/ui/chart.tsx`, `Frontend/src/app/components/ui/select.tsx`, `Frontend/src/app/components/ui/alert-dialog.tsx`, `src/app/components/ui/select.tsx`, `Frontend/src/app/components/ui/navigation-menu.tsx`, `Frontend/src/app/pages/ApplicantDashboard.tsx`, `Frontend/src/app/components/ui/utils.ts`, `Frontend/src/app/components/ui/command.tsx`, `Frontend/src/app/components/ui/toggle-group.tsx`, `Frontend/src/app/components/ui/alert.tsx`, `src/app/components/ui/alert.tsx`, `Frontend/src/app/components/ui/context-menu.tsx`?**
  _High betweenness centrality (0.064) - this node is a cross-community bridge._
- **Why does `cn()` connect `CLAUDE.md` to `src/app/pages/ApplicantDashboard.tsx`, `src/app/components/ui/context-menu.tsx`, `src/app/components/ui/sidebar.tsx`, `class-variance-authority`, `src/app/components/ui/carousel.tsx`, `src/app/components/ui/form.tsx`, `src/app/components/ui/chart.tsx`, `src/app/components/ui/alert-dialog.tsx`, `src/app/components/ui/drawer.tsx`, `src/app/components/ui/navigation-menu.tsx`, `src/app/components/ui/utils.ts`, `src/app/components/ui/toggle-group.tsx`, `src/app/components/ui/command.tsx`, `src/app/components/ui/menubar.tsx`?**
  _High betweenness centrality (0.048) - this node is a cross-community bridge._
- **Why does `User` connect `User` to `types.py`, `routes/applications.py`, `ApplicationsQuery`, `AuthMutation`, `AdminMutation`, `JobsQuery`, `routes/jobs.py`, `schemas.py`, `database.py`, `schema.py`, `routes/admin.py`?**
  _High betweenness centrality (0.018) - this node is a cross-community bridge._
- **Are the 13 inferred relationships involving `User` (e.g. with `AdminMutation` and `AdminQuery`) actually correct?**
  _`User` has 13 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ApplicationStatus`, `RequiredSkillInput`, `JobSearchInput` to the rest of the system?**
  _269 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `CLAUDE.md` be split into smaller, more focused modules?**
  _Cohesion score 0.05004389815627744 - nodes in this community are weakly interconnected._
- **Should `cn` be split into smaller, more focused modules?**
  _Cohesion score 0.05649717514124294 - nodes in this community are weakly interconnected._