"""Arithmetic control checks for a helper-routed room."""

from swirl import dido, slips


def after_cross(right_paper):
    result = dido.room_across((None, right_paper))
    assert result is not None and result[0] == 76
    return result[1][0]


def check():
    # Establish both residents through the actual crossing operation.
    crossed_a = dido.room_across((None, (29, 47)))
    crossed_b = dido.room_across((None, (47, 29)))
    assert crossed_a == (76, ((76, 47), None))
    assert crossed_b == (76, ((47, 76), None))
    a, b = crossed_a[1][0], crossed_b[1][0]

    # Four resident/helper combinations.
    a_fresh = dido.side_offer((a, None), (1, 2))
    a_moved = dido.side_offer((a, None), (3, 2))
    b_fresh = dido.side_offer((b, None), (1, 2))
    b_moved = dido.side_offer((b, None), (3, 2))
    assert a_fresh == ((a, (3, 2)), None)
    assert a_moved == ((a, None), (3, 5))
    assert b_fresh == ((b, None), (3, 2))
    assert b_moved == ((b, (3, 5)), None)

    # The traveller is prepared before the resident's orientation is known.
    traveller = slips.move((70, 4))
    assert traveller == (70, 74)
    fresh_package = slips.join(traveller, (1, 2))
    moved_package = slips.join(traveller, (3, 2))
    assert fresh_package == (71, 76)
    assert moved_package == (73, 76)

    # Check every package against both filled desks. These are independent
    # counterfactual contacts, not four papers available in one run.
    desk_a = a_fresh[0]
    desk_b = b_moved[0]
    contact_a_to_a = dido.side_offer(desk_a, moved_package)
    contact_fresh_to_a = dido.side_offer(desk_a, fresh_package)
    contact_fresh_to_b = dido.side_offer(desk_b, fresh_package)
    contact_moved_to_b = dido.side_offer(desk_b, moved_package)
    assert contact_a_to_a == ((None, slips.join(a, (3, 2))), (149, 76))
    assert contact_fresh_to_a == (desk_a, (147, 76))
    assert contact_fresh_to_b == ((None, slips.join(b, (3, 5))), (147, 76))
    assert contact_moved_to_b == (desk_b, (149, 76))

    # Same-height contacts remain valid across different smaller entries.
    # room_across makes both alternative resident orientations from actual
    # positive papers, without treating (3,1) as a possible move result.
    alternate_a = after_cross((26, 50))
    alternate_b = after_cross((50, 26))
    assert alternate_a == (76, 50)
    assert alternate_b == (50, 76)
    same_height_a = (alternate_a, (3, 2))
    same_height_b = (alternate_b, (4, 5))
    assert dido.side_offer(same_height_a, moved_package) == (
        (None, slips.join(*same_height_a)), (149, 76)
    )
    assert dido.side_offer(same_height_b, fresh_package) == (
        (None, slips.join(*same_height_b)), (147, 76)
    )

    # First branch. The first helper seats, the second helper misses at the
    # full desk, and its returned paper joins the traveller.
    helper_miss_a = dido.side_offer(desk_a, (1, 2))
    assert helper_miss_a == (desk_a, (3, 2))
    package_a = slips.join(traveller, helper_miss_a[1])
    assert package_a == moved_package
    catch_a = dido.side_offer(desk_a, package_a)
    assert catch_a == ((None, slips.join(a, (3, 2))), (149, 76))
    across_a = dido.room_across(catch_a[0])
    assert across_a == (128, ((79, 128), None))

    # Second branch. The first rejection supplies the real (3,2) operand.
    bounced = b_fresh[1]
    assert bounced == (3, 2)
    seated_b = dido.side_offer(b_fresh[0], bounced)
    assert seated_b == ((b, (3, 5)), None)
    package_b = slips.join(traveller, (1, 2))
    assert package_b == fresh_package
    catch_b = dido.side_offer(seated_b[0], package_b)
    assert catch_b == ((None, slips.join(b, (3, 5))), (147, 76))
    across_b = dido.room_across(catch_b[0])
    assert across_b == (131, ((131, 81), None))

    # If the resident moves once, the mark 76 becomes 123. The fixed package
    # still carries 76 and no longer matches the full desk's contacts.
    changed = slips.move(b)
    assert changed == (123, 76)
    changed_first = dido.side_offer((changed, None), (1, 2))
    assert changed_first == ((changed, (3, 2)), None)
    changed_second = dido.side_offer(changed_first[0], (1, 2))
    assert changed_second == (changed_first[0], (3, 2))
    stale_package = slips.join(traveller, changed_second[1])
    assert stale_package == (73, 76)
    stale_result = dido.side_offer(changed_second[0], stale_package)
    assert stale_result == (changed_second[0], (149, 76))

    return {
        "four_combinations": (a_fresh, a_moved, b_fresh, b_moved),
        "packages": (fresh_package, moved_package),
        "four_contacts": (
            contact_a_to_a,
            contact_fresh_to_a,
            contact_fresh_to_b,
            contact_moved_to_b,
        ),
        "same_height_histories": (same_height_a, same_height_b),
        "routes": (across_a, across_b),
        "changed_76": (changed, stale_result),
    }


if __name__ == "__main__":
    print(check())
