package com.museum.service;

import com.museum.entity.Activity;
import com.museum.repository.ActivityRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import java.util.List;

@Service
public class ActivityService {
    @Autowired
    private ActivityRepository activityRepository;
    
    public List<Activity> findByMuseumId(Long museumId) {
        return activityRepository.findByMuseumId(museumId);
    }
    
    public Activity save(Activity activity) {
        return activityRepository.save(activity);
    }
    
    public void deleteById(Long id) {
        activityRepository.deleteById(id);
    }
}