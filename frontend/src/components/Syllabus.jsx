import React from 'react';
import { BookOpen, Clock } from 'lucide-react';
import { courseData } from '../mockData';

const Syllabus = () => {
  return (
    <section className="py-20" id="syllabus">
      <div className="container">
        <div className="text-center mb-12">
          <h2 className="heading-1 mb-4">Course Syllabus</h2>
          <p className="body-large text-secondary max-w-2xl mx-auto">
            19 weeks of comprehensive training in AI & ML with the HumanCodex framework
          </p>
        </div>

        <div className="ai-grid">
          {courseData.syllabus.map((module, index) => (
            <div key={module.id} className="voice-card hover-lift">
              <div className="flex items-start justify-between mb-4">
                <div className="flex items-center gap-3">
                  <div className="w-12 h-12 rounded-full bg-primary text-white flex items-center justify-center font-bold">
                    {index + 1}
                  </div>
                  <div>
                    <h3 className="heading-3">{module.module}</h3>
                  </div>
                </div>
                <div className="flex items-center gap-1 text-muted">
                  <Clock className="w-4 h-4" />
                  <span className="caption">{module.duration}</span>
                </div>
              </div>

              <ul className="space-y-3">
                {module.topics.map((topic, idx) => (
                  <li key={topic} className="flex items-start gap-2 body-small">
                    <BookOpen className="w-4 h-4 mt-1 text-primary flex-shrink-0" />
                    <span>{topic}</span>
                  </li>
                ))}
              </ul>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
};

export default Syllabus;
