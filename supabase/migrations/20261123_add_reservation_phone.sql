-- MER PLATES: Reservation phone number feature.
-- Existing reservations retain NULL phone numbers.

ALTER TABLE public.reservations
ADD COLUMN IF NOT EXISTS phone_number text;

-- Preserve the original function for older APK versions.

CREATE OR REPLACE FUNCTION public.book_restaurant_table(
    p_restaurant_id bigint,
    p_table_id bigint,
    p_booking_date date,
    p_booking_time time without time zone,
    p_guests integer,
    p_phone_number text
)
RETURNS bigint
LANGUAGE plpgsql
SET search_path TO ''
AS $function$
DECLARE
    v_reservation_id bigint;
    v_phone text;
BEGIN
    IF auth.uid() IS NULL THEN
        RAISE EXCEPTION 'Please log in first';
    END IF;

    v_phone := btrim(p_phone_number);

    IF v_phone IS NULL
       OR v_phone !~ '^\+?[0-9 ]{7,20}$'
       OR length(regexp_replace(v_phone, '[^0-9]', '', 'g')) NOT BETWEEN 7 AND 15
    THEN
        RAISE EXCEPTION 'Please enter a valid phone number';
    END IF;

    IF p_booking_date + p_booking_time
       <= now() AT TIME ZONE 'Europe/London' THEN
        RAISE EXCEPTION 'Please choose a future date and time';
    END IF;

    IF p_guests < 1 OR NOT EXISTS (
        SELECT 1
        FROM public.restaurant_tables
        WHERE id = p_table_id
          AND restaurant_id = p_restaurant_id
          AND is_active = true
          AND capacity >= p_guests
    ) THEN
        RAISE EXCEPTION 'This table is not suitable for your party';
    END IF;

    INSERT INTO public.reservations (
        restaurant_id,
        table_id,
        user_id,
        booking_date,
        booking_time,
        guests,
        phone_number
    )
    VALUES (
        p_restaurant_id,
        p_table_id,
        auth.uid(),
        p_booking_date,
        p_booking_time,
        p_guests,
        v_phone
    )
    RETURNING id INTO v_reservation_id;

    RETURN v_reservation_id;

EXCEPTION
    WHEN exclusion_violation OR unique_violation THEN
        RAISE EXCEPTION 'This table is already booked for that time';
END;
$function$;
