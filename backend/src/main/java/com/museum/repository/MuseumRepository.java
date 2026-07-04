package com.museum.repository;

import com.museum.entity.Museum;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import java.util.List;

public interface MuseumRepository extends JpaRepository<Museum, Long> {
    @Query("SELECT m FROM Museum m WHERE m.name LIKE %:keyword%")
    List<Museum> searchByName(@Param("keyword") String keyword);
}