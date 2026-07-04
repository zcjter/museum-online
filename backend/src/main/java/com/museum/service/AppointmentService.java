package com.museum.service;

import com.museum.entity.Appointment;
import com.museum.repository.AppointmentRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import java.util.Date;
import java.util.List;
import java.util.Optional;

@Service
public class AppointmentService {
    @Autowired
    private AppointmentRepository appointmentRepository;
    
    public List<Appointment> findByMuseumId(Long museumId) {
        return appointmentRepository.findByMuseumIdOrderByCreateTimeDesc(museumId);
    }
    
    public List<Appointment> findPending() {
        return appointmentRepository.findByStatusOrderByCreateTimeDesc("PENDING");
    }
    
    public List<Appointment> findAll() {
        return appointmentRepository.findAll();
    }
    
    public List<Appointment> findByUserId(Long userId) {
        return appointmentRepository.findByUserIdOrderByCreateTimeDesc(userId);
    }
    
    public Optional<Appointment> findById(Long id) {
        return appointmentRepository.findById(id);
    }
    
    public Appointment save(Appointment appointment) {
        return appointmentRepository.save(appointment);
    }
    
    public Appointment review(Long id, String status, String reviewRemark, String reviewerName) {
        Optional<Appointment> opt = appointmentRepository.findById(id);
        if (opt.isPresent()) {
            Appointment appointment = opt.get();
            appointment.setStatus(status);
            appointment.setReviewTime(new Date());
            appointment.setReviewerName(reviewerName);
            appointment.setReviewRemark(reviewRemark);
            return appointmentRepository.save(appointment);
        }
        return null;
    }
    
    public void deleteById(Long id) {
        appointmentRepository.deleteById(id);
    }
}
