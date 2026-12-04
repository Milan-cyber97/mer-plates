-- MER PLATES database security hardening
-- Applied to Supabase on 4 December 2026.

BEGIN;

REVOKE TRUNCATE, TRIGGER, REFERENCES ON TABLE
    public.favourites,
    public.menu_items,
    public.profiles,
    public.reservations,
    public.restaurant_hours,
    public.restaurant_staff,
    public.restaurant_tables,
    public.restaurants,
    public.reviews
FROM anon, authenticated;

-- Retain the active-table SELECT policy.
DROP POLICY IF EXISTS "Read tables"
ON public.restaurant_tables;

-- Remove redundant menu-reading policy.
DROP POLICY IF EXISTS "Read menus"
ON public.menu_items;

COMMIT;
