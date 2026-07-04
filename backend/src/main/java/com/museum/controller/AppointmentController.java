package com.museum.controller;

import com.museum.entity.Appointment;
import com.museum.service.AppointmentService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/api")
@CrossOrigin(origins = "*")
public class AppointmentController {
    @Autowired
    private AppointmentService appointmentService;
    
    @GetMapping("/museums/{museumId}/appointments")
    public ResponseEntity<List<Appointment>> list(@PathVariable Long museumId) {
        return ResponseEntity.ok(appointmentService.findByMuseumId(museumId));
    }
    
    @GetMapping("/appointments")
    public ResponseEntity<List<Appointment>> all() {
        return ResponseEntity.ok(appointmentService.findAll());
    }
    
    @GetMapping("/appointments/user/{userId}")
    public ResponseEntity<List<Appointment>> userAppointments(@PathVariable Long userId) {
        return ResponseEntity.ok(appointmentService.findByUserId(userId));
    }
    
    @GetMapping("/appointments/pending")
    public ResponseEntity<List<Appointment>> pending() {
        return ResponseEntity.ok(appointmentService.findPending());
    }
    
    @PostMapping("/museums/{museumId}/appointments")
    public ResponseEntity<Appointment> create(@PathVariable Long museumId, @RequestBody Appointment appointment) {
        appointment.setMuseumId(museumId);
        appointment.setStatus("PENDING");
        if (appointment.getVisitDate() == null) {
            return ResponseEntity.badRequest().build();
        }
        return ResponseEntity.ok(appointmentService.save(appointment));
    }
    
    @PostMapping("/appointments/{id}/review")
    public ResponseEntity<Appointment> review(@PathVariable Long id, @RequestBody Map<String, String> params) {
        String status = params.get("status");
        String reviewRemark = params.get("reviewRemark");
        String reviewerName = params.get("reviewerName");
        Appointment appointment = appointmentService.review(id, status, reviewRemark, reviewerName);
        if (appointment == null) {
            return ResponseEntity.notFound().build();
        }
        return ResponseEntity.ok(appointment);
    }
    
    @PutMapping("/appointments/{id}")
    public ResponseEntity<Appointment> update(@PathVariable Long id, @RequestBody Map<String, String> params) {
        Appointment appointment = appointmentService.save(new Appointment());
        appointment.setId(id);
        if (params.get("status") != null) {
            appointment.setStatus(params.get("status"));
        }
        if (params.get("remark") != null) {
            appointment.setRemark(params.get("remark"));
        }
        return ResponseEntity.ok(appointmentService.save(appointment));
    }
    
    @DeleteMapping("/appointments/{id}")
    public ResponseEntity<Void> delete(@PathVariable Long id) {
        appointmentService.deleteById(id);
        return ResponseEntity.ok().build();
    }
}
