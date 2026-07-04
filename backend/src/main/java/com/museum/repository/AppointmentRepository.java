package com.museum.repository;

import com.museum.entity.Appointment;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.List;

public interface AppointmentRepository extends JpaRepository<Appointment, Long> {
    List<Appointment> findByMuseumIdOrderByCreateTimeDesc(Long museumId);
    List<Appointment> findByStatusOrderByCreateTimeDesc(String status);
    List<Appointment> findByUserIdOrderByCreateTimeDesc(Long userId);
}
