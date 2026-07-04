package com.museum.repository;

import com.museum.entity.MuseumRating;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.List;

public interface MuseumRatingRepository extends JpaRepository<MuseumRating, Long> {
    List<MuseumRating> findByMuseumIdOrderByCreateTimeDesc(Long museumId);
}
