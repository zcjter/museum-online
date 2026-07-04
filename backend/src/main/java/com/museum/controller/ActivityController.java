package com.museum.controller;

import com.museum.entity.Activity;
import com.museum.service.ActivityService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import java.util.List;

@RestController
@RequestMapping("/api")
@CrossOrigin(origins = "*")
public class ActivityController {
    @Autowired
    private ActivityService activityService;
    
    @GetMapping("/museums/{museumId}/activities")
    public ResponseEntity<List<Activity>> list(@PathVariable Long museumId) {
        List<Activity> activities = activityService.findByMuseumId(museumId);
        return ResponseEntity.ok(activities);
    }
    
    @PostMapping("/museums/{museumId}/activities")
    public ResponseEntity<Activity> create(@PathVariable Long museumId, @RequestBody Activity activity) {
        activity.setMuseumId(museumId);
        Activity saved = activityService.save(activity);
        return ResponseEntity.ok(saved);
    }
    
    @PutMapping("/activities/{id}")
    public ResponseEntity<Activity> update(@PathVariable Long id, @RequestBody Activity activity) {
        activity.setId(id);
        Activity saved = activityService.save(activity);
        return ResponseEntity.ok(saved);
    }
    
    @DeleteMapping("/activities/{id}")
    public ResponseEntity<Void> delete(@PathVariable Long id) {
        activityService.deleteById(id);
        return ResponseEntity.ok().build();
    }
}